from setuptools import setup

setup(
    name="myApp",
    version="1.0",
    description="Справочник сотрудников",
    py_modules=["main", "database", "employee", "data_generator"],
    entry_points={
        "console_scripts": [
            "myApp=main:main",
        ],
    },
    python_requires=">=3.7",
    install_requires=[],
)
