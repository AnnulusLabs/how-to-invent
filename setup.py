from setuptools import find_packages, setup


setup(
    name="how-to-invent",
    version="0.1.0",
    description="Promptable invention sprints for AnnulusLabs projects.",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    include_package_data=True,
)
