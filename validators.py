"""validators.py - input validation and safe JSON handling"""
import json
import os


def get_float(prompt, min_value=None, max_value=None, allow_zero=True):
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
        except ValueError:
            print("Error: enter a number, not text.")
            continue
        if value < 0:
            print("Error: the number cannot be negative.")
            continue
        if value == 0 and not allow_zero:
            print("Error: the number must be greater than zero.")
            continue
        if min_value is not None and value < min_value:
            print(f"Error: the number must be at least {min_value}.")
            continue
        if max_value is not None and value > max_value:
            print(f"Error: the number must be at most {max_value}.")
            continue
        return value


def get_int(prompt, min_value=None, max_value=None, allow_zero=True):
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Error: enter a whole number (no decimals or letters).")
            continue
        if value < 0:
            print("Error: the number cannot be negative.")
            continue
        if value == 0 and not allow_zero:
            print("Error: the number must be greater than zero.")
            continue
        if min_value is not None and value < min_value:
            print(f"Error: the number must be at least {min_value}.")
            continue
        if max_value is not None and value > max_value:
            print(f"Error: the number must be at most {max_value}.")
            continue
        return value


def get_non_empty_string(prompt):
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("Error: this field cannot be empty.")


def get_choice(prompt, choices):
    choices_lower = [c.lower() for c in choices]
    while True:
        answer = input(prompt).strip().lower()
        if answer in choices_lower:
            return answer
        print("Error: choose one of: " + ", ".join(choices))


def get_menu_choice(prompt, max_option):
    return get_int(prompt, min_value=1, max_value=max_option, allow_zero=False)


def safe_load_json(path, default=None):
    if default is None:
        default = {}
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return default
    except json.JSONDecodeError:
        print(f"Warning: {path} is corrupted. A backup copy will be made.")
        try:
            os.replace(path, path + ".corrupted")
        except OSError:
            pass
        return default
    except PermissionError:
        print(f"Error: no permission to read {path}.")
        return default
    except OSError as e:
        print(f"Error reading file: {e}")
        return default


def safe_save_json(path, data):
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
        return True
    except (PermissionError, OSError) as e:
        print(f"Error: could not save: {e}")
        return False
    except TypeError as e:
        print(f"Error: data cannot be saved: {e}")
        return False
