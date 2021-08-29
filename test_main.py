import subprocess


def test_hello():
    proc = subprocess.Popen(
        ['./a.out'], stdout=subprocess.PIPE, stdin=subprocess.PIPE)
    out = proc.communicate(input='')[0].decode().strip()
    assert out == 'Hello, Classroom!'
