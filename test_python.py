with open('python_test_result.txt', 'w') as f:
    f.write('Python is working!\n')
    import sys
    f.write(f'Version: {sys.version}\n')
    f.write('Test passed.\n')