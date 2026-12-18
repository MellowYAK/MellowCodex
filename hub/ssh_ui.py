"""Native Qt SSH Manager. Credential entry stays in this local dialog."""
from __future__ import annotations

import ctypes
from pathlib import Path
from uuid import uuid4
from concurrent.futures import ThreadPoolExecutor
from PySide6.QtCore import Qt, Signal, QObject, QTimer
from PySide6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QFormLayout,
    QTableWidget, QTableWidgetItem, QPushButton, QLineEdit, QSpinBox,
    QComboBox, QCheckBox, QLabel, QMessageBox, QFileDialog, QInputDialog,
    QDialogButtonBox, QTextEdit)

from .i18n import t
from .ssh_allow import SSHAllowError, normalize_host
from .ssh_local import LocalSSHEnrollment, parse_local_password_line, probe_host_key


def _protect_window(dialog):
    # Masked password fields remain the primary protection. Windows 10/11
    # display affinity also excludes this top-level window from normal capture.
    try:
        ctypes.windll.user32.SetWindowDisplayAffinity(int(dialog.winId()), 0x11)
    except Exception:
        pass


class _Worker(QObject):
    finished = Signal(object, object)


_PROBE_POOL = ThreadPoolExecutor(max_workers=2, thread_name_prefix="ssh-host-probe")


class ServerEditor(QDialog):
    def __init__(self, parent, enrollment, language, record=None, prefill=None, method=None, require_credential=False):
        super().__init__(parent)
        self.service, self.language, self.record = enrollment, language, record
        self.require_credential = require_credential
        self._private_key = None
        self._key_path = None
        self._host_key = None
        self._tr = lambda key: t("ssh."+key, language)
        self.setWindowTitle(self._tr("edit_server" if record else "add_server"))
        self.setModal(True)
        self.resize(620, 420)
        layout = QVBoxLayout(self)
        form = QFormLayout()
        layout.addLayout(form)
        data = dict(record or {})
        data.update(prefill or {})
        if record and (data.get("host"),data.get("port")) != (record["host"],record["port"]):
            data["fingerprint"] = None
        self.name = QLineEdit(data.get("name", ""))
        self.host = QLineEdit(data.get("host", ""))
        self.user = QLineEdit(data.get("username", ""))
        self.port = QSpinBox(); self.port.setRange(1, 65535); self.port.setValue(data.get("port", 22))
        self.method = QComboBox()
        self.method.addItem(self._tr("password"), "password")
        self.method.addItem(self._tr("key"), "key")
        self.method.setCurrentIndex(self.method.findData(method or data.get("authentication", "password")))
        self.fingerprint = QLineEdit(data.get("fingerprint") or "")
        self.fingerprint.setPlaceholderText("SHA256:…")
        self.password = QLineEdit()
        self.password.setEchoMode(QLineEdit.Password)
        if record and record.get("credential_saved") and not require_credential:
            self.password.setPlaceholderText(self._tr("credential_saved_hint"))
        self.passphrase = QLineEdit()
        self.passphrase.setEchoMode(QLineEdit.Password)
        self.key_button = QPushButton(self._tr("choose_key"))
        self.key_button.clicked.connect(self._choose_key)
        self.key_label = QLabel(self._tr("credential_saved_hint" if record and record.get("credential_saved") and record.get("authentication")=="key" and not require_credential else "no_key_selected"))
        self.enabled = QCheckBox(self._tr("enabled"))
        self.enabled.setChecked(bool(data.get("enabled", False)) if prefill and "enabled" in prefill else
            data.get("enabled", False) or (record is not None and not record.get("fingerprint") and not require_credential))
        self.confirmed = QCheckBox(self._tr("confirm_fingerprint"))
        for key, widget in (("name", self.name), ("host", self.host), ("username", self.user),
                            ("port", self.port), ("authentication", self.method),
                            ("fingerprint", self.fingerprint), ("password", self.password),
                            ("key_passphrase", self.passphrase)):
            form.addRow(self._tr(key), widget)
        form.addRow(self.key_button, self.key_label)
        form.addRow(self.enabled); form.addRow(self.confirmed)
        hint = QLabel(self._tr("first_use_hint")); hint.setWordWrap(True); layout.addWidget(hint)
        self.probe = QPushButton(self._tr("probe_key"))
        self.probe.clicked.connect(self._probe); layout.addWidget(self.probe)
        self.probe_status = QLabel(); self.probe_status.setWordWrap(True)
        layout.addWidget(self.probe_status)
        self._probe_worker = _Worker(self)
        self._probe_worker.finished.connect(self._probe_done, Qt.QueuedConnection)
        self.enabled.setToolTip(self._tr("first_use_hint"))
        self.confirmed.setToolTip(self._tr("verify_out_of_band"))
        paste = QPushButton(self._tr("paste_local_entry")); paste.clicked.connect(self._paste); layout.addWidget(paste)
        buttons = QDialogButtonBox()
        save = buttons.addButton(self._tr("save"), QDialogButtonBox.AcceptRole)
        cancel = buttons.addButton(self._tr("cancel"), QDialogButtonBox.RejectRole)
        self.save_button = save
        self._save_after_probe = False
        self._expected_probe_pin = None
        save.clicked.connect(self._save); cancel.clicked.connect(self.reject)
        layout.addWidget(buttons)
        self.method.currentIndexChanged.connect(self._mode)
        self.method.currentIndexChanged.connect(lambda _: self.confirmed.setChecked(False))
        for field in (self.host, self.user, self.fingerprint):
            field.textChanged.connect(lambda _: self.confirmed.setChecked(False))
        self.port.valueChanged.connect(lambda _: self.confirmed.setChecked(False))
        self._mode()
        _protect_window(self)

    def _mode(self):
        key = self.method.currentData() == "key"
        self.password.setEnabled(not key); self.key_button.setEnabled(key)
        self.passphrase.setEnabled(key)

    def _choose_key(self):
        path, _ = QFileDialog.getOpenFileName(self, self._tr("choose_key"))
        if path:
            # Keep only the filename in the widget; never show key material.
            self._key_path = Path(path)
            self.key_label.setText(self._key_path.name)

    def _paste(self):
        value, ok = QInputDialog.getText(self, self._tr("paste_local_entry"),
                    self._tr("local_entry_hint"), QLineEdit.Password)
        if not ok:
            return
        try:
            user, host, password = parse_local_password_line(value)
            self.user.setText(user); self.host.setText(host)
            self.method.setCurrentIndex(self.method.findData("password"))
            self.password.setText(password)
        except Exception:
            QMessageBox.warning(self, self._tr("error"), self._tr("invalid_entry"))

    def _probe(self, save_after=False):
        if not self.probe.isEnabled():
            return
        try:
            endpoint = (normalize_host(self.host.text().strip()), self.port.value())
        except SSHAllowError:
            self.probe_status.setText(self._tr("invalid_entry"))
            return
        self._save_after_probe = bool(save_after)
        self._expected_probe_pin = self.fingerprint.text().strip() or None
        self.probe.setEnabled(False)
        self.save_button.setEnabled(False)
        self.probe_status.setText(self._tr("working"))
        self.confirmed.setChecked(False)
        worker = self._probe_worker
        future = _PROBE_POOL.submit(probe_host_key, *endpoint)
        def done(f):
            try:
                result = f.result()
            except Exception:
                result = {"error": "host_key_probe_failed"}
            try:
                worker.finished.emit(endpoint, result)
            except RuntimeError:
                pass
        future.add_done_callback(done)

    def _probe_done(self, endpoint, result):
        self.probe.setEnabled(True)
        self.save_button.setEnabled(True)
        save_after = self._save_after_probe
        self._save_after_probe = False
        if not self.isVisible():
            return
        try:
            current = (normalize_host(self.host.text().strip()), self.port.value())
        except SSHAllowError:
            current = None
        if current != endpoint:
            self.probe_status.setText(self._tr("invalid_entry"))
            return
        if result.get("error"):
            self.probe_status.setText(self._tr("connection_failed") + ": " + result["error"])
            return
        if self.fingerprint.text().strip() != (self._expected_probe_pin or ""):
            self.probe_status.setText(self._tr("invalid_entry"))
            return
        if self._expected_probe_pin and self._expected_probe_pin != result["fingerprint"]:
            self._host_key = None
            self.probe_status.setText(self._tr("host_key_mismatch"))
            return
        self._host_key = result
        self.fingerprint.setText(result["fingerprint"])
        self.confirmed.setChecked(False)
        self.probe_status.setText(self._tr("probe_key") + ": " + self._tr("yes") + "\n"
                                  + self._tr("authentication") + ": " + self._tr("no") + "\n"
                                  + self._tr("first_use_hint"))
        if save_after:
            self._confirm_observed_key()

    def _confirm_observed_key(self):
        key = self._host_key
        if not key or not self.enabled.isChecked():
            return
        endpoint = (normalize_host(self.host.text().strip()), self.port.value())
        if (key["host"], key["port"]) != endpoint or key["fingerprint"] != self.fingerprint.text().strip():
            self.probe_status.setText(self._tr("invalid_entry"))
            return
        message = t("ssh.first_use_question", self.language, host=key["host"], port=key["port"], fingerprint=key["fingerprint"])
        if QMessageBox.question(self, self._tr("fingerprint"), message, QMessageBox.Yes | QMessageBox.No, QMessageBox.No) != QMessageBox.Yes:
            self.probe_status.setText(self._tr("first_use_declined"))
            return
        self.confirmed.setChecked(True)
        self._save()

    def _save(self):
        if not self.probe.isEnabled():
            return
        method = self.method.currentData()
        secret = None
        try:
            host = normalize_host(self.host.text().strip())
            username = self.user.text().strip()
            port = self.port.value()
            fingerprint = self.fingerprint.text().strip() or None
            confirmed = self.confirmed.isChecked()
            old = self.record or {}
            same_account = (host, port, username, method) == (
                old.get("host"), old.get("port"), old.get("username"), old.get("authentication"))
            same_pin = bool(same_account and old.get("fingerprint") and fingerprint == old["fingerprint"])
            if self.require_credential and not (self.password.text() if method=="password" else self._key_path):
                QMessageBox.warning(self, self._tr("error"), self._tr("credential_required"))
                return
            if confirmed and not fingerprint:
                raise SSHAllowError("invalid_fingerprint")
            if self.enabled.isChecked() and not confirmed and not (same_pin and old.get("enabled")):
                # Local first-use approval is explicit; never silently trust a key.
                # A stored or manually entered pin must still match the observed key.
                if self._host_key and (self._host_key["host"], self._host_key["port"], self._host_key["fingerprint"]) == (host, port, fingerprint):
                    self._confirm_observed_key()
                else:
                    self._probe(save_after=True)
                return
            if old.get("fingerprint") and not (confirmed or same_pin):
                # Never silently discard a previously trusted pin.
                QMessageBox.warning(self, self._tr("error"), self._tr("verify_out_of_band"))
                return
            trusted_pin = fingerprint if confirmed or same_pin else None
            enabled = bool(self.enabled.isChecked() and
                           (confirmed or (same_pin and old.get("enabled"))))
            if method == "password":
                secret = self.password.text() or None
            elif self._key_path is not None:
                if self._key_path.stat().st_size > 262144:
                    raise ValueError("key_size")
                secret = self._key_path.read_text(encoding="utf-8")
            self.saved_record = self.service.save(
                name=self.name.text().strip() or host, host=host, port=port,
                username=username, authentication=method, fingerprint=trusted_pin,
                secret=secret, passphrase=self.passphrase.text() or None,
                server_id=old.get("id"), enabled=enabled,
                public_host_key=self._host_key if confirmed and self._host_key and
                self._host_key["host"]==host and self._host_key["port"]==port and
                self._host_key["fingerprint"]==trusted_pin else None)
        except Exception:
            QMessageBox.warning(self, self._tr("error"), self._tr("save_failed"))
            return
        finally:
            secret = None
        self.accept()

    def done(self, result):
        self.password.clear(); self.passphrase.clear()
        self._private_key = None
        super().done(result)


class SSHManagerDialog(QDialog):
    """Owner UI; remote requests can open it, never confirm or fill secrets."""

    def __init__(self, parent, language="en", enrollment=None, run=None):
        super().__init__(parent)
        self.service = enrollment or LocalSSHEnrollment()
        self.language = language
        self._tr = lambda key: t("ssh."+key, language)
        self.run = run
        self.session_id = None
        self.setWindowTitle(self._tr("manager"))
        self.resize(980, 540)
        layout = QVBoxLayout(self)
        self.table = QTableWidget(0, 6)
        self.table.setHorizontalHeaderLabels([self._tr(k) for k in ("name", "host", "username", "port", "authentication", "enabled")])
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.horizontalHeader().setStretchLastSection(True)
        layout.addWidget(self.table)
        bar = QHBoxLayout(); layout.addLayout(bar)
        for key, callback in (("add_server", self.add), ("edit_server", self.edit),
                              ("delete_server", self.remove), ("revoke", self.revoke),
                              ("change_password", lambda: self.edit(method="password")),
                              ("ssh_keys", lambda: self.edit(method="key"))):
            b = QPushButton(self._tr(key)); b.clicked.connect(callback); bar.addWidget(b)
        second = QHBoxLayout(); layout.addLayout(second)
        for key, callback in (("test_connection", lambda: self.perform("ssh_test_connection")),
                              ("connect", lambda: self.perform("ssh_connect")),
                              ("disconnect", self.disconnect),
                              ("active_connections", lambda: self.perform("ssh_connections_list", selected=False)),
                              ("connection_logs", self.logs), ("open_folder", self.open_folder)):
            b = QPushButton(self._tr(key)); b.clicked.connect(callback); second.addWidget(b)
        self.status = QLabel(); self.status.setWordWrap(True); layout.addWidget(self.status)
        self._busy = False
        self.refresh()

    def selected(self):
        row = self.table.currentRow()
        if 0 <= row < len(self.records):
            return self.records[row]
        return None

    def refresh(self):
        self.records = self.service.owner_records()
        self.table.setRowCount(len(self.records))
        for row, data in enumerate(self.records):
            vals = (data["name"], data["host"], data["username"], str(data["port"]),
                    self._tr(data["authentication"]), self._tr("yes" if data["enabled"] else "no"))
            for col, value in enumerate(vals):
                item = QTableWidgetItem(value)
                if col == 5 and not data.get("fingerprint"):
                    item.setToolTip(self._tr("first_use_hint"))
                self.table.setItem(row, col, item)
        self.table.resizeColumnsToContents()
        if self.records and self.table.currentRow() < 0:
            self.table.selectRow(0)

    def add(self, checked=False, prefill=None):
        editor = ServerEditor(self, self.service, self.language, prefill=prefill)
        if editor.exec() == QDialog.Accepted:
            self.refresh()
            if not editor.saved_record.get("fingerprint"):
                self.status.setText(self._tr("first_use_hint"))

    def edit(self, checked=False, method=None, record=None, prefill=None, require_credential=False):
        record = record or self.selected()
        if record:
            editor = ServerEditor(self, self.service, self.language, record=record, method=method,
                                  prefill=prefill, require_credential=require_credential or method is not None)
            if editor.exec() == QDialog.Accepted:
                self.refresh()
                if not editor.saved_record.get("fingerprint"):
                    self.status.setText(self._tr("first_use_hint"))
                else:
                    self.status.clear()

    def remove(self, checked=False, record=None):
        record = record or self.selected()
        if record and QMessageBox.question(self, self._tr("delete_server"),
                   self._tr("confirm_delete")+"\n"+record["name"]) == QMessageBox.Yes:
            try:
                self.service.remove(record["id"])
                self.refresh()
            except Exception:
                self.status.setText(self._tr("save_failed"))

    def revoke(self, checked=False, record=None):
        record = record or self.selected()
        if record and QMessageBox.question(self, self._tr("revoke"),
                   self._tr("confirm_revoke")+"\n"+record["name"]) == QMessageBox.Yes:
            try:
                self.service.revoke(record["id"])
                self.refresh()
            except Exception:
                self.status.setText(self._tr("save_failed"))

    def perform(self, operation, selected=True):
        if self._busy:
            return
        record = self.selected()
        if selected and not record:
            self.status.setText(self._tr("invalid_entry"))
            return
        if selected and not record.get("enabled"):
            # The local owner can actually negotiate the host key without sending
            # credentials. Explicit local first-use approval enables login.
            editor = ServerEditor(self, self.service, self.language, record=record)
            editor.enabled.setChecked(True)
            QTimer.singleShot(0, editor._save)
            if editor.exec() != QDialog.Accepted:
                self.status.setText(self._tr("first_use_declined"))
                return
            record = editor.saved_record
            self.refresh()
            if not record.get("enabled"):
                self.status.setText(self._tr("enabled") + ": " + self._tr("no") + " — " + self._tr("first_use_hint"))
                return
        if self.run is None:
            self.status.setText(self._tr("runtime_unavailable"))
            return
        args = {"server_id": record["id"]} if selected else {}
        self._busy = True
        self.status.setText(self._tr("working"))
        self.run(operation, args, lambda result: self._result(result, operation))

    def _result(self, result, operation=None):
        self._busy = False
        if result.get("state") == "connected" and result.get("session_id"):
            self.session_id = result["session_id"]
        elif result.get("state") == "disconnected" and result.get("session_id") == self.session_id:
            self.session_id = None
        if result.get("connections") is not None:
            rows = result["connections"]
            text = "\n".join(f"{x['username']}@{x['host']}:{x['port']}  {x['session_id']}" for x in rows)
            QMessageBox.information(self, self._tr("active_connections"), text or self._tr("no_connections"))
        label = {"ssh_test_connection": "test_connection", "ssh_connect": "connect",
                 "ssh_disconnect": "disconnect", "ssh_connections_list": "active_connections"}.get(operation)
        prefix = self._tr(label) + ": " if label else ""
        if result.get("error"):
            message = self._tr("connection_failed") + " (" + str(result["error"]) + ")"
        elif result.get("state") in ("queued","running","pending"):
            message = self._tr("working") + " (" + str(result.get("task_id","")) + ")"
        elif result.get("authenticated") is True:
            message = self._tr("authentication") + ": " + self._tr("yes")
        elif result.get("state") in ("connected","disconnected"):
            message = self._tr("yes")
        elif result.get("connections") is not None:
            message = str(len(result["connections"]))
        else:
            message = self._tr("operation_returned")
        self.status.setText(prefix + message)
        self.refresh()

    def disconnect(self):
        if self._busy:
            return
        if self.run is None:
            self.status.setText(self._tr("runtime_unavailable"));return
        self._busy = True
        self.status.setText(self._tr("working"))
        def choose(result):
            self._busy = False
            if result.get("error") or result.get("state") == "pending":
                self._result(result, "ssh_connections_list");return
            rows=result.get("connections",[])
            if not rows:
                self.status.setText(self._tr("no_connections"));return
            labels=[f"{r['username']}@{r['host']}:{r['port']} ({r['session_id']})" for r in rows]
            picked,ok=QInputDialog.getItem(self,self._tr("disconnect"),
                self._tr("active_connections"),labels,0,False)
            if ok:
                self._busy = True
                self.status.setText(self._tr("working"))
                self.run("ssh_disconnect",{"session_id":rows[labels.index(picked)]["session_id"]},
                         lambda receipt: self._result(receipt, "ssh_disconnect"))
            else:
                self.status.clear()
        self.run("ssh_connections_list",{},choose)

    def logs(self):
        dialog = QDialog(self); dialog.setWindowTitle(self._tr("connection_logs")); dialog.resize(750, 450)
        layout = QVBoxLayout(dialog); view = QTextEdit(); view.setReadOnly(True); layout.addWidget(view)
        import json
        path = self.service.root / "logs" / "events.jsonl"
        rows = []
        if path.is_file():
            try:
                for line in path.read_text(encoding="utf-8").splitlines()[-200:]:
                    item = json.loads(line)
                    rows.append(" | ".join(str(item.get(k, "")) for k in ("time", "operation", "state", "target_id")))
            except Exception:
                rows = []
        view.setPlainText("\n".join(rows)); dialog.exec()

    def open_folder(self):
        from PySide6.QtGui import QDesktopServices
        from PySide6.QtCore import QUrl
        QDesktopServices.openUrl(QUrl.fromLocalFile(str(self.service.root)))

    def accept_request(self, data):
        self.refresh()
        op = data.get("operation")
        if op == "ssh_server_add":
            self.add(prefill={k:data[k] for k in ("host","port","username","name") if k in data})
        elif op in ("ssh_server_edit", "ssh_server_remove"):
            record = next((s for s in self.records if s["id"] == data.get("server_id")), None)
            if record:
                if op == "ssh_server_remove":
                    self.remove(record=record)
                else:
                    action = data.get("action", "edit")
                    if action == "revoke":
                        self.revoke(record=record)
                    elif action in ("change_password", "change_key"):
                        self.edit(record=record, method="password" if action=="change_password" else "key",
                                  require_credential=True, prefill={"enabled":record["enabled"]})
                    elif action in ("enable", "disable"):
                        self.edit(record=record, prefill={"enabled":action=="enable"})
                    elif action=="edit":
                        self.edit(record=record, prefill={k:data[k] for k in
                            ("name","host","username","port","enabled","authentication") if k in data})

class ManualSSHBridge(QObject):
    # Manual owner UI uses the same durable Hub task runner as MCP.
    # No separate SSH transport, broker, credentials or task queue.
    finished=Signal(object,object)
    def __init__(self,parent=None):
        super().__init__(parent)
        self.pool=ThreadPoolExecutor(max_workers=1,thread_name_prefix="ssh-owner-ui")
        self.finished.connect(self._deliver,Qt.QueuedConnection)
        self.chat_id=None
    def _deliver(self,callback,result):
        callback(result)
    def run(self,operation,args,callback):
        future=self.pool.submit(self._execute,operation,dict(args))
        def done(f):
            try:result=f.result()
            except Exception as exc:
                # Never display HTTP body, headers, or secrets.
                status = getattr(getattr(exc, "response", None), "status_code", None)
                result = {"error": "ssh_manual_http_" + str(status) if status else "ssh_manual_task_failed"}
            self.finished.emit(callback,result)
        future.add_done_callback(done)
    def _execute(self,operation,args):
        import httpx,time,json,os
        from .config import STATE,PORT
        from .ssh_allow import default_ssh_root
        # Same authenticated local Hub client used by the native desktop.
        key=(STATE/"hub.key").read_text(encoding="utf-8").strip()
        def receipt(task):
            raw=task.get("result") or {}
            return json.loads(raw) if isinstance(raw,str) else raw
        with httpx.Client(base_url=f"http://127.0.0.1:{PORT}",
                          headers={"x-hub-key":key},timeout=20,trust_env=False) as client:
            def call(method,path,body=None):
                response=client.request(method,"/api"+path,json=body)
                response.raise_for_status()
                return response.json()
            if self.chat_id is None:
                # A neutral workspace is deliberately separate from the vault.
                workspace=default_ssh_root().parent/"SSH-Workspace"
                workspace.mkdir(parents=True,exist_ok=True)
                project=call("POST","/projects",{"path":str(workspace),"name":"SSH Manager"})
                chat=call("POST","/chats",{"project_id":project["id"],
                                            "conversation_key":"native-ssh-manager-local"})
                self.chat_id=chat["id"]
            task=call("POST","/chats/"+self.chat_id+"/direct-action",
                {"request_id":"ssh-ui-"+uuid4().hex,"instruction":"SSH: "+operation,
                 "tool":operation,"arguments":args})
            tid=task["id"]
            deadline=time.monotonic()+90
            while task.get("state") not in ("waiting_review","waiting_user","done","failed","cancelled","paused"):
                if time.monotonic()>deadline:return {"state":"pending","task_id":tid}
                time.sleep(.5);task=call("GET","/tasks/"+tid)
            value=receipt(task)
            actions=value.get("actions",[])
            exact=[a for a in actions if a.get("tool")==operation and a.get("args")==args and a.get("state")=="complete"]
            result=exact[0].get("result") if len(exact)==1 else None
            if not isinstance(result,dict):
                return {"error":"ssh_manual_result_unavailable","task_id":tid,"task_state":task.get("state")}
            # A definitive failed network/authentication receipt is not an
            # uncertain action. Close that stopped task without approving it or
            # retrying the connection; preserve all policy/pending blockers.
            known_failures={"authentication_failed","network_connection_failed",
                            "host_key_changed","host_key_verification_failed",
                            "server_not_authorized","session_not_found",
                            "server_authorization_changed","host_key_unapproved"}
            if task.get("state")=="waiting_user" and result.get("state")=="failed" and result.get("error") in known_failures:
                if len(actions)==1 and value.get("execution_succeeded") is False:
                    closed=call("POST","/tasks/"+tid+"/control",{"command":"cancel","expected_revision":task["revision"]})
                    return {**result,"task_id":tid,"task_state":closed.get("state")}
            if task.get("state")=="waiting_review" and value.get("execution_succeeded") is True:
                # Review only the actual exact operation receipt, not a submitted task.
                expected={"ssh_test_connection":lambda r:r.get("authenticated") is True,
                    "ssh_connect":lambda r:r.get("state")=="connected" and bool(r.get("session_id")),
                    "ssh_disconnect":lambda r:r.get("state")=="disconnected",
                    "ssh_connections_list":lambda r:isinstance(r.get("connections"),list)}
                if operation in expected and expected[operation](result):
                    call("POST","/tasks/"+tid+"/review",{"decision":"approve",
                        "expected_revision":task["revision"],
                        "reason":"Native SSH Manager observed the exact requested operation receipt."})
            return {**result,"task_id":tid}
