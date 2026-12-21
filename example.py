def notifications(current, desired):
    changed = [path for path, value in desired.items() if current.get(path) != value]
    return (sorted(changed), int(bool(changed)))


if __name__ == "__main__":
    assert notifications({}, {"a":"x","b":"y"}) == (["a","b"],1)
    assert notifications({"a":"x"},{"a":"x"}) == ([],0)
    assert notifications({}, {}) == ([],0)
    print("All examples passed")
