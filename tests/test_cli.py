import numpy as np

from pyfortdb import File
from pyfortdb.cli import main


def test_cli_list_info_validate_and_extract(tmp_path,capsys):
    path=tmp_path/'cli.bin'
    csv_path=tmp_path/'values.csv'
    npz_path=tmp_path/'values.npz'
    db=File(path)
    db+={'values':np.array([[1,2],[3,4]],dtype=np.int32)}

    assert main(['list',str(path)])==0
    assert 'values' in capsys.readouterr().out

    assert main(['info',str(path),'values'])==0
    info_output=capsys.readouterr().out
    assert 'integer(kind=4)' in info_output
    assert '2x2' in info_output

    assert main(['validate',str(path)])==0
    assert 'ok' in capsys.readouterr().out

    assert main(['extract',str(path),'values',str(csv_path),'--format','csv'])==0
    assert csv_path.read_text().splitlines()==['1,2','3,4']

    assert main(['convert',str(path),str(npz_path)])==0
    converted=np.load(npz_path)
    np.testing.assert_array_equal(converted['values'],np.array([[1,2],[3,4]],dtype=np.int32))
