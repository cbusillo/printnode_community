import pytest

from printnode_community import util


@pytest.mark.parametrize('expected,camel_case', [
    ('hello_world', 'HelloWorld')])
def test_camel_to_underscore(expected, camel_case):
    assert expected == util.camel_to_underscore(camel_case)
