import shutil
import subprocess

import numpy as np
import pytest

from pyfortdb import File


@pytest.mark.skipif(shutil.which('gfortran') is None,reason='gfortran is not installed')
def test_python_reads_fortran_generated_file(tmp_path):
    exe=tmp_path/'write_smoke.exe'
    subprocess.run(
        [
            'gfortran',
            '-ffree-form',
            'fortdb.f',
            'tests/fortran/write_smoke.f90',
            '-o',
            str(exe),
        ],
        check=True,
    )
    subprocess.run([str(exe)],cwd=tmp_path,check=True)

    db=File(tmp_path/'fortran_smoke.bin')
    assert db.datasets==['i4','r8','names']
    np.testing.assert_array_equal(db['i4'],np.array([1,2,3],dtype=np.int32))
    np.testing.assert_allclose(db['r8'],np.array([[1.0,3.0],[2.0,4.0]],dtype=np.float64))
    assert [item.strip() for item in db['names'].tolist()]==['alpha','beta']
