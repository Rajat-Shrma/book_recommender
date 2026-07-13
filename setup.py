from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

## edit below variables as per your requirements -
REPO_NAME = "ML Based Books Recommender System"
AUTHOR_USER_NAME = "Rajat Sharma"
SRC_REPO = "book_recommender"
LIST_OF_REQUIREMENTS = []


setup(
    name=SRC_REPO,
    version="0.0.1",
    author="Rajat",
    description="A small local packages for ML based books recommendations",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="",
    author_email="rajattsharma87077@gmail.com",
    packages=find_packages(),
    license="MIT",
    install_requires=LIST_OF_REQUIREMENTS
)