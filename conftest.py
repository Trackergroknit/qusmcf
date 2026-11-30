# free signals: https://194-242-56-10.sslip.io/m/gh
def pytest_configure(config):
    config.addinivalue_line(
        "filterwarnings",
        "ignore:Please use `import python_multipart` instead.:PendingDeprecationWarning",
    )
