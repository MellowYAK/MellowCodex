"""Named MCP SSH tools routed through the existing native task admission."""
from __future__ import annotations

from .ssh_native import SSH_NAMES


def register(mcp, direct_action, get_task, cancel_task, local, ident, read, write):
    async def invoke(chat_id, request_id, operation, arguments):
        return await direct_action(chat_id, request_id, "SSH: "+operation, operation, arguments)

    @mcp.tool(annotations=read)
    async def ssh_servers_list(chat_id: str, request_id: str) -> dict:
        """List all saved servers, including disabled drafts, with credential presence only. Resolve a name/host to an exact ID before choosing a server. Never request passwords in chat."""
        return await invoke(chat_id, request_id, "ssh_servers_list", {})

    @mcp.tool(annotations=write)
    async def ssh_manager_open(chat_id: str, request_id: str) -> dict:
        """Open the native local SSH Manager; no credentials may be entered through MCP."""
        return await invoke(chat_id, request_id, "ssh_manager_open", {})

    @mcp.tool(annotations=write)
    async def ssh_server_add(chat_id: str, request_id: str, host: str, username: str,
                             port: int=22, name: str|None=None) -> dict:
        """Request local server enrollment. The owner verifies the host key and enters the secret locally."""
        args = dict(host=host, username=username, port=port)
        if name is not None: args["name"] = name
        return await invoke(chat_id, request_id, "ssh_server_add", args)

    @mcp.tool(annotations=write)
    async def ssh_server_edit(chat_id: str, request_id: str, server_id: str,
                              action: str="edit", name: str|None=None, host: str|None=None,
                              username: str|None=None, port: int|None=None,
                              enabled: bool|None=None, authentication: str|None=None) -> dict:
        """Manage an existing server, even disabled. action: edit, change_password, change_key, enable, disable, revoke. Optional non-secret metadata for edit. A local dialog confirms the operation; password/key is entered only locally. An opened dialog is not a completed edit."""
        args = dict(server_id=server_id, action=action)
        args.update({k:v for k,v in dict(name=name,host=host,username=username,port=port,
                    enabled=enabled,authentication=authentication).items() if v is not None})
        return await invoke(chat_id, request_id, "ssh_server_edit", args)

    @mcp.tool(annotations=read)
    async def ssh_server_probe(chat_id: str, request_id: str, server_id: str) -> dict:
        """Probe a saved server's SSH host key without authentication, even if disabled. Reports observed key only; does not grant trust."""
        return await invoke(chat_id, request_id, "ssh_server_probe", dict(server_id=server_id))

    @mcp.tool(annotations=write)
    async def ssh_server_remove(chat_id: str, request_id: str, server_id: str) -> dict:
        """Open local confirmation for removing an SSH server; never delete silently."""
        return await invoke(chat_id, request_id, "ssh_server_remove", dict(server_id=server_id))

    @mcp.tool(annotations=write)
    async def ssh_test_connection(chat_id: str, request_id: str, server_id: str) -> dict:
        """Test authentication of an approved account; close the temporary session."""
        return await invoke(chat_id, request_id, "ssh_test_connection", dict(server_id=server_id))

    @mcp.tool(annotations=write)
    async def ssh_connect(chat_id: str, request_id: str, server_id: str) -> dict:
        """Connect an approved server. Reuse the observed chat-scoped session_id."""
        return await invoke(chat_id, request_id, "ssh_connect", dict(server_id=server_id))

    @mcp.tool(annotations=write)
    async def ssh_disconnect(chat_id: str, request_id: str, session_id: str) -> dict:
        """Close an observed SSH session belonging to this chat."""
        return await invoke(chat_id, request_id, "ssh_disconnect", dict(session_id=session_id))

    @mcp.tool(annotations=write)
    async def ssh_execute(chat_id: str, request_id: str, session_id: str,
                          command: str, timeout: int=60) -> dict:
        """Run an authorized remote command. Use durable task status; do not replay uncertain effects."""
        return await invoke(chat_id, request_id, "ssh_execute",
                            dict(session_id=session_id, command=command, timeout=timeout))

    @mcp.tool(annotations=write)
    async def ssh_upload(chat_id: str, request_id: str, session_id: str,
                         path: str, remote_path: str, timeout: int=60) -> dict:
        """Upload an authorized workspace file through the observed SSH session."""
        return await invoke(chat_id, request_id, "ssh_upload", dict(
            session_id=session_id, path=path, remote_path=remote_path, timeout=timeout))

    @mcp.tool(annotations=write)
    async def ssh_download(chat_id: str, request_id: str, session_id: str,
                           path: str, remote_path: str, timeout: int=60) -> dict:
        """Download a remote file to a new authorized workspace path; no overwrite."""
        return await invoke(chat_id, request_id, "ssh_download", dict(
            session_id=session_id, path=path, remote_path=remote_path, timeout=timeout))

    @mcp.tool(annotations=read)
    async def ssh_connections_list(chat_id: str, request_id: str) -> dict:
        """List current active sessions belonging to this chat."""
        return await invoke(chat_id, request_id, "ssh_connections_list", {})

    @mcp.tool(annotations=read)
    async def ssh_logs(chat_id: str, request_id: str) -> dict:
        """Read filtered SSH connection event metadata for this chat."""
        return await invoke(chat_id, request_id, "ssh_logs", {})

    async def ssh_task(chat_id, task_id):
        # Existing Hub chat association and exact durable task receipt; no
        # independent queue and no trust in a caller-supplied tool name.
        chat = await local("/api/chats/"+ident(chat_id))
        turns = chat.get("turns", [])
        owned = any(isinstance(turn, dict) and (
            turn.get("id") == task_id or turn.get("task_id") == task_id or
            isinstance(turn.get("task"), dict) and turn["task"].get("id") == task_id
        ) for turn in turns)
        if not owned:
            return None
        task = await get_task(ident(task_id))
        body = task.get("task", task)
        if body.get("goal") not in {"SSH: "+name for name in SSH_NAMES}:
            return None
        return task

    @mcp.tool(annotations=read)
    async def ssh_execute_status(chat_id: str, task_id: str) -> dict:
        """Read the existing durable SSH task in this chat; queued/running is not completion."""
        task = await ssh_task(chat_id, task_id)
        return task if task is not None else {"state":"blocked","error":"ssh_task_not_found"}

    @mcp.tool(annotations=write)
    async def ssh_cancel(chat_id: str, task_id: str, expected_revision: int) -> dict:
        """Cancel this chat's exact SSH task through existing task control; remote completion may be unknown."""
        task = await ssh_task(chat_id, task_id)
        if task is None:
            return {"state":"blocked","error":"ssh_task_not_found"}
        body = task.get("task", task)
        if body.get("revision") != expected_revision:
            return {"state":"blocked","error":"task_revision_changed"}
        return await cancel_task(chat_id, task_id, expected_revision)
