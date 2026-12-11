"""Strict oracle for current ordered MIDI, controller, state and file comparisons."""
def assert_forward_equal(before,after,context):
    assert before==after,('current ordered output/state/files changed from a331219d',context)


def write_git_reference(root,destination):
    """Git supports this absolute reference for normal clones and worktrees."""
    import subprocess
    gitdir=subprocess.check_output(['git','rev-parse','--absolute-git-dir'],cwd=root,text=True).strip()
    destination.write_text('gitdir: '+gitdir+'\n')
