from hub.development.runner import test_environment as build_env


def test_preserve_windows_runtime_context_without_application_credentials():
    source={'SystemRoot':'C:/Windows','ProgramData':'C:/ProgramData',
            'USERPROFILE':'C:/Users/example','LOCALAPPDATA':'C:/Users/example/AppData/Local',
            'USERDOMAIN':'HOST','USERNAME':'example','PATH':'C:/Windows',
            'OPENAI_API_KEY':'not-for-tests','LOCAL_AGENT_ROOT':'other-root',
            'PYTHONPATH':'untrusted','PYTEST_ADDOPTS':'--ignore=tests','OWNER_TOKEN':'secret'}
    actual=build_env(source)
    assert actual['ProgramData']==source['ProgramData']
    assert actual['USERPROFILE']==source['USERPROFILE']
    assert actual['LOCALAPPDATA']==source['LOCALAPPDATA']
    assert actual['USERDOMAIN']=='HOST'
    assert actual['PYTHONUTF8']=='1'
    assert actual['PYTEST_DISABLE_PLUGIN_AUTOLOAD']=='1'
    assert not set(('OPENAI_API_KEY','LOCAL_AGENT_ROOT','PYTHONPATH','PYTEST_ADDOPTS','OWNER_TOKEN')) & set(actual)
    assert 'USERNAME' not in build_env({})
