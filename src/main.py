import json

def detect_hung_benches(benches: dict) -> list:
    """Identify hung infotainment test benches."""
    return [bench for bench, status in benches.items() if status == 'hung']

def execute_recovery_playbook(benches: dict, playbook: dict) -> dict:
    """Execute recovery playbook for hung benches."""
    for bench in detect_hung_benches(benches):
        if bench in playbook:
            benches[bench] = 'recovered'
    return benches

def generate_recovery_playbook(benches: dict) -> dict:
    """Generate a simple recovery playbook."""
    return {bench: 'reboot' for bench in benches if benches[bench] == 'hung'}

def demo() -> dict:
    """Run demo functions on sample data."""
    benches = {
        'bench1': 'running',
        'bench2': 'hung',
        'bench3': 'hung'
    }
    playbook = generate_recovery_playbook(benches)
    return execute_recovery_playbook(benches, playbook)

if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
