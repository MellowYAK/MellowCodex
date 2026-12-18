import json
from pathlib import Path

MODES=('background','split')

def load_presentation(state):
    try:
        mode=json.loads((Path(state)/'ui-preferences.json').read_text(encoding='utf-8'))['chatgpt_presentation']
        return mode if mode in MODES else 'split'
    except (OSError,ValueError,KeyError,TypeError):return 'split'

def save_presentation(state,mode):
    if mode not in MODES:raise ValueError('Choose background or split')
    save_preference(state,'chatgpt_presentation',mode)

def save_preference(state,key,value):
    path=Path(state)/'ui-preferences.json';path.parent.mkdir(parents=True,exist_ok=True)
    try:data=json.loads(path.read_text(encoding='utf-8'))
    except (OSError,ValueError):data={}
    data[key]=value
    temporary=path.with_suffix('.tmp');temporary.write_text(json.dumps(data),encoding='utf-8');temporary.replace(path)

def load_input_mode(state):
    try:mode=json.loads((Path(state)/'ui-preferences.json').read_text(encoding='utf-8'))['input_mode']
    except (OSError,ValueError,KeyError,TypeError):return 'auto'
    return mode if mode in ('auto','quiet','physical') else 'auto'

def save_input_mode(state,mode):
    if mode not in ('auto','quiet','physical'):raise ValueError('Choose auto, quiet or physical')
    save_preference(state,'input_mode',mode)

def input_mode_conflict(state, tool):
    """Describe incompatible native input without changing policy or sending input."""
    mode=load_input_mode(state)
    if mode=='physical' and tool=='window_act':
        route=['focus_window','window_inspect','desktop_action']
    elif mode=='quiet' and tool in ('desktop_action','focus_window'):
        route=['window_inspect','window_act']
    else:
        return None
    return {'state':'blocked','code':'input_mode_mismatch','input_mode':mode,
            'requested_tool':tool,'suggested_route':route,
            'input_sent':False,'effect_started':False,
            'error':'Native input tool is incompatible with the configured input mode',
            'next_action':'Inspect current task/audit state if retrying; use a fresh observation and an authorized suggested route. No automatic action conversion.'}
