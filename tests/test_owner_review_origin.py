"""The isolated in-app owner form must keep same-site provenance checks."""

from hub.mcp_gateway import PUBLIC, _owner_form_provenance


def test_owner_form_provenance_preserves_explicit_cross_site_rejection():
    assert _owner_form_provenance({"origin": PUBLIC})
    assert _owner_form_provenance({"origin": "null", "sec-fetch-site": "same-origin"})
    assert _owner_form_provenance({"origin": "null"})  # relay removed Fetch Metadata
    assert not _owner_form_provenance({"origin": "null", "sec-fetch-site": "cross-site"})
    assert not _owner_form_provenance({"origin": "https://other.example"})
