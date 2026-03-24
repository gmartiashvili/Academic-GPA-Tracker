from project import valid_input
from project import File
import os
import json
import pytest

def main():
    test_wrong_valid_input()
    test_valid_input()
    test_File()

def test_wrong_valid_input():
    assert valid_input("a") == None

def test_valid_input():
    assert valid_input("1") == 1

def test_File():
    file_name = "giogio.json"
    if os.path.exists(file_name):
        os.remove(file_name)
    f = File(file_name)
    assert f.create() is True
    assert os.path.exists(file_name)


    f.data = [{"test": "data"}]
    f.save()

    new_f = File(file_name)
    new_f.load()

    assert new_f.data == [{"test": "data"}]

    os.remove(file_name)
