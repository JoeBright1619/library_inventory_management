"""Unit tests for utility functions and classes."""

import pytest
import json
import tempfile
from pathlib import Path
from unittest.mock import patch, MagicMock

from src.library_inventory_management.utils.file_handler import FileHandler
from src.library_inventory_management.utils.validators import validate_string, pause
from src.library_inventory_management.utils.input_handler import safe_input


class TestFileHandler:
    """Test cases for FileHandler utility."""

    def test_file_handler_creates_file_if_not_exists(self, tmp_path):
        """Test that FileHandler creates a file if it doesn't exist."""
        data_dir = tmp_path / "data"
        data_dir.mkdir()
        
        file_path = data_dir / "test.json"
        handler = FileHandler(path=file_path)
        
        # File should be created with empty list
        assert file_path.exists()
        assert handler.read() == []

    def test_file_handler_read(self, tmp_path):
        """Test reading from a JSON file."""
        data_dir = tmp_path / "data"
        data_dir.mkdir()
        file_path = data_dir / "test.json"
        
        test_data = [{"key": "value"}]
        with open(file_path, "w") as f:
            json.dump(test_data, f)
        
        handler = FileHandler("test.json")
        handler.path = file_path
        
        assert handler.read() == test_data

    def test_file_handler_write(self, tmp_path):
        """Test writing to a JSON file."""
        data_dir = tmp_path / "data"
        data_dir.mkdir()
        file_path = data_dir / "test.json"
        
        handler = FileHandler("test.json")
        handler.path = file_path
        
        test_data = [{"key": "value"}, {"another": "item"}]
        handler.write(test_data)
        
        # Verify the file was written correctly
        with open(file_path, "r") as f:
            written_data = json.load(f)
        
        assert written_data == test_data

    def test_file_handler_read_write_roundtrip(self, tmp_path):
        """Test that data can be written and read back correctly."""
        data_dir = tmp_path / "data"
        data_dir.mkdir()
        file_path = data_dir / "test.json"
        
        handler = FileHandler("test.json")
        handler.path = file_path
        
        original_data = [
            {"title": "Book 1", "author": "Author 1"},
            {"title": "Book 2", "author": "Author 2"}
        ]
        
        handler.write(original_data)
        read_data = handler.read()
        
        assert read_data == original_data

    def test_file_handler_creates_data_directory(self, tmp_path):
        """Test that FileHandler creates the data directory if it doesn't exist."""
        data_dir = tmp_path / "data"
        
        # Ensure data directory doesn't exist
        if data_dir.exists():
            data_dir.rmdir()
        
        handler = FileHandler(path=data_dir)
        
        # Data directory should be created
        assert data_dir.exists()


class TestValidators:
    """Test cases for validation functions."""

    def test_validate_string_valid(self):
        """Test validating a valid string."""
        # Should not raise an exception
        validate_string("valid string", "field_name")

    def test_validate_string_empty(self):
        """Test that empty string raises ValueError."""
        with pytest.raises(ValueError, match="must be a non-empty string"):
            validate_string("", "field_name")

    def test_validate_string_none(self):
        """Test that None raises ValueError."""
        with pytest.raises(ValueError, match="must be a non-empty string"):
            validate_string(None, "field_name")

    def test_validate_string_not_string(self):
        """Test that non-string types raise ValueError."""
        with pytest.raises(ValueError, match="must be a non-empty string"):
            validate_string(123, "field_name")
        
        with pytest.raises(ValueError, match="must be a non-empty string"):
            validate_string([], "field_name")

    def test_pause_function(self, monkeypatch):
        """Test the pause function waits for user input."""
        # Mock input to simulate user pressing Enter
        mock_input = MagicMock(return_value="")
        monkeypatch.setattr("builtins.input", mock_input)
        
        pause()
        
        mock_input.assert_called_once_with("\nPress Enter to continue...")


class TestInputHandler:
    """Test cases for input handling functions."""

    def test_safe_input_normal(self, monkeypatch):
        """Test safe_input with normal input."""
        mock_input = MagicMock(return_value="normal input")
        monkeypatch.setattr("builtins.input", mock_input)
        
        result = safe_input("Enter something: ")
        
        assert result == "normal input"
        mock_input.assert_called_once_with("Enter something: ")

    def test_safe_input_keyboard_interrupt(self, monkeypatch):
        """Test safe_input handles KeyboardInterrupt gracefully."""
        mock_input = MagicMock(side_effect=KeyboardInterrupt())
        mock_print = MagicMock()
        monkeypatch.setattr("builtins.input", mock_input)
        monkeypatch.setattr("builtins.print", mock_print)
        
        result = safe_input("Enter something: ")
        
        assert result is None
        mock_print.assert_called_once_with("\nInput cancelled.")

