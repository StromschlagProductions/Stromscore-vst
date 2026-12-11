"""Strict oracle for current ordered MIDI, controller, state and file comparisons."""
def assert_forward_equal(before,after,context):
    assert before==after,('current ordered output/state/files changed from a331219d',context)
