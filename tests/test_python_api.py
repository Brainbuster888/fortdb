import numpy as np
import pytest

from pyfortdb import File, FortDBFormatError, validate_file


def test_roundtrip_numpy_arrays_and_scalars(tmp_path):
    path=tmp_path/'sample.bin'
    values={
        'i4':np.array([1,2,3],dtype=np.int32),
        'r4':np.array([1.5,2.5],dtype=np.float32),
        'i8_scalar':7,
        'r8_matrix':np.array([[1.0,2.0,3.0],[4.0,5.0,6.0]],dtype=np.float64),
        'text':'ok',
        'flags':np.array([True,False,True],dtype=bool),
        'labels':np.array(['red','blue']),
    }

    db=File(path)
    db+=values

    loaded=File(path)
    assert loaded.datasets==list(values)
    np.testing.assert_array_equal(loaded['i4'],values['i4'])
    np.testing.assert_allclose(loaded['r4'],values['r4'])
    assert loaded['i8_scalar'].item()==7
    np.testing.assert_allclose(loaded['r8_matrix'],values['r8_matrix'])
    assert loaded['text'].item()=='ok'
    np.testing.assert_array_equal(loaded['flags'],values['flags'])
    assert [item.strip() for item in loaded['labels'].tolist()]==['red','blue']


def test_remove_and_rewrite(tmp_path):
    path=tmp_path/'remove.bin'
    db=File(path)
    db+={'keep':np.array([1,2],dtype=np.int32),'drop':np.array([3,4],dtype=np.int32)}

    db-='drop'

    loaded=File(path)
    assert loaded.datasets==['keep']
    assert 'drop' not in loaded


def test_metadata_iteration_and_validation(tmp_path):
    path=tmp_path/'metadata.bin'
    db=File(path)
    db+={'matrix':np.arange(6,dtype=np.int32).reshape(2,3)}

    loaded=File(path)
    info=loaded.info('matrix')
    assert info.name=='matrix'
    assert info.type_id==1
    assert info.shape==(2,3)
    assert info.size==24
    assert [dataset.name for dataset in loaded]==['matrix']
    assert validate_file(path)==[]


def test_duplicate_dataset_names_are_rejected(tmp_path):
    path=tmp_path/'duplicate.bin'
    db=File(path)
    db+={'data':np.array([1],dtype=np.int32)}

    with pytest.raises(ValueError,match='dataset already exists'):
        db+={'data':np.array([2],dtype=np.int32)}


def test_invalid_file_reports_format_error(tmp_path):
    path=tmp_path/'broken.bin'
    path.write_bytes(b'xx')

    with pytest.raises(FortDBFormatError):
        File(path)
    assert validate_file(path)
