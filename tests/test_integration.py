#!/usr/bin/env python3
"""Integration tests - verify hardened code is used in main app"""

import sys
from pathlib import Path

def test_cli_imports_hardened_bitcoin_payments():
    """Verify cli.py imports hardened version"""
    cli_file = Path('swxtch/cli.py').read_text()
    
    assert 'bitcoin_payments_hardened' in cli_file, \
        "❌ cli.py must import bitcoin_payments_hardened"
    
    assert 'from .bitcoin_payments import' not in cli_file, \
        "❌ cli.py must NOT import original bitcoin_payments"
    
    print("✅ TEST 1: cli.py imports hardened bitcoin_payments")

def test_test_file_imports_hardened():
    """Verify test_bitcoin_payments.py imports hardened"""
    test_file = Path('tests/test_bitcoin_payments.py').read_text()
    
    assert 'bitcoin_payments_hardened' in test_file, \
        "❌ test_bitcoin_payments.py must import hardened"
    
    print("✅ TEST 2: test_bitcoin_payments.py imports hardened")

def test_hardened_code_importable():
    """Verify hardened code can be imported"""
    try:
        from swxtch import bitcoin_payments_hardened
        from swxtch import boot_hardened
        print("✅ TEST 3: Hardened modules importable")
    except ImportError as e:
        print(f"❌ Import failed: {e}")
        raise

def test_hardened_functions_exist():
    """Verify required functions exist"""
    from swxtch import bitcoin_payments_hardened
    
    required = ['get_bitcoin_manager', 'BTC_Manager']
    for func in required:
        assert hasattr(bitcoin_payments_hardened, func), \
            f"❌ Missing function: {func}"
    
    print("✅ TEST 4: Hardened functions exist")

def test_app_imports_work():
    """Verify app imports work"""
    try:
        from swxtch.cli import main
        print("✅ TEST 5: App imports successful")
    except ImportError as e:
        print(f"❌ App import failed: {e}")
        raise

def test_no_vulnerable_imports():
    """Verify no imports from original vulnerable code"""
    cli_file = Path('swxtch/cli.py').read_text()
    
    assert 'from .bitcoin_payments import' not in cli_file, \
        "❌ cli.py still imports original bitcoin_payments"
    
    print("✅ TEST 6: No vulnerable imports detected")

def test_file_permissions_secure():
    """Verify sensitive files have secure permissions"""
    files = [
        'swxtch/bitcoin_payments_hardened.py',
        'swxtch/boot_hardened.py',
        'security_verification_suite.py'
    ]
    
    for f in files:
        stat = Path(f).stat()
        mode = oct(stat.st_mode)[-3:]
        assert mode == '600', f"❌ {f} has wrong permissions: {mode}"
    
    print("✅ TEST 7: File permissions are secure (600)")

if __name__ == '__main__':
    tests = [
        test_cli_imports_hardened_bitcoin_payments,
        test_test_file_imports_hardened,
        test_hardened_code_importable,
        test_hardened_functions_exist,
        test_app_imports_work,
        test_no_vulnerable_imports,
        test_file_permissions_secure,
    ]
    
    failed = 0
    for test in tests:
        try:
            test()
        except Exception as e:
            print(f"❌ FAILED: {test.__name__}")
            print(f"  Error: {e}")
            failed += 1
    
    print(f"\n{'='*60}")
    if failed == 0:
        print(f"✅ ALL {len(tests)} INTEGRATION TESTS PASSED")
        sys.exit(0)
    else:
        print(f"❌ {failed} of {len(tests)} tests FAILED")
        sys.exit(1)
