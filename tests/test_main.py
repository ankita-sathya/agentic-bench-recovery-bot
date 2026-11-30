from src.main import detect_hung_benches, execute_recovery_playbook, generate_recovery_playbook, demo

def test_detect_hung_benches():
    benches = {
        'bench1': 'running',
        'bench2': 'hung',
        'bench3': 'hung'
    }
    assert detect_hung_benches(benches) == ['bench2', 'bench3']

def test_execute_recovery_playbook():
    benches = {
        'bench1': 'running',
        'bench2': 'hung',
        'bench3': 'hung'
    }
    playbook = generate_recovery_playbook(benches)
    assert execute_recovery_playbook(benches, playbook) == {'bench1': 'running', 'bench2': 'recovered', 'bench3': 'recovered'}

def test_generate_recovery_playbook():
    benches = {
        'bench1': 'running',
        'bench2': 'hung',
        'bench3': 'hung'
    }
    assert generate_recovery_playbook(benches) == {'bench2': 'reboot', 'bench3': 'reboot'}

def test_demo():
    assert demo() == {'bench1': 'running', 'bench2': 'recovered', 'bench3': 'recovered'}
