import contextlib
import unittest
from unittest.mock import Mock

from mellow_guard.core import GuardConflict, GuardCore


class RecoverRetryTests(unittest.TestCase):
    def setUp(self):
        self.core = GuardCore.__new__(GuardCore)
        self.core._authorize = Mock()
        self.core._validated_update = Mock(return_value={})
        self.core._install = Mock()
        self.core.services = Mock()
        self.core.services.healthy.return_value = True
        self.core.journal = Mock()
        self.core.journal.lock.return_value = contextlib.nullcontext()
        self.core.journal.record.side_effect = lambda _, state, **fields: dict(state=state, **fields)
        self.request = {"recover": True, "update_id": "update", "request_id": "retry-new"}

    def test_failed_recovery_accepts_new_identity_and_preserves_attempt(self):
        self.core.journal.status.return_value = {
            "state": "RECOVERY_REQUIRED", "recovery_request_id": "retry-old",
            "rollback_error": "previous health failure"}
        result = self.core.recover(self.request, credential="credential")
        self.assertEqual(result["state"], "ROLLED_BACK")
        self.assertEqual(self.core.journal.record.call_args_list[0].kwargs["recovery_attempts"],
                         [{"request_id": "retry-old", "error": "previous health failure"}])
        self.core.services.stop.assert_called_once()

    def test_same_identity_is_idempotent(self):
        state = {"state": "RECOVERY_REQUIRED", "recovery_request_id": "retry-new"}
        self.core.journal.status.return_value = state
        self.assertIs(self.core.recover(self.request, credential="credential"), state)
        self.core.services.stop.assert_not_called()

    def test_different_identity_rejected_during_uncertain_state(self):
        self.core.journal.status.return_value = {
            "state": "ROLLING_BACK", "recovery_request_id": "retry-old"}
        with self.assertRaises(GuardConflict):
            self.core.recover(self.request, credential="credential")
        self.core.services.stop.assert_not_called()


if __name__ == "__main__":
    unittest.main()
