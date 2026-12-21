# Awesome Ansible

Avoid duplicate service restarts when several templates change.

## Decision

Compare restarting after each template with notifying one handler from both tasks. Render two changed files and count the handler invocations at the end of the play. Run again with identical variables and expect zero changes. Use check mode on disposable hosts before deployment.

## Reading path

1. [Render a template](https://docs.ansible.com/ansible/latest/collections/ansible/builtin/template_module.html)
2. [Review handler timing](https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_handlers.html)
3. [Preview changes](https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_checkmode.html)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def notifications(current, desired):
    changed = [path for path, value in desired.items() if current.get(path) != value]
    return (sorted(changed), int(bool(changed)))

assert notifications({}, {"a":"x","b":"y"}) == (["a","b"],1)
assert notifications({"a":"x"},{"a":"x"}) == ([],0)
assert notifications({}, {}) == ([],0)
```

## Limitations

A single notification window is modeled. Handler flushes, failed tasks and unsupported check mode modules require separate tests. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
