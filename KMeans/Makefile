all: get_data
	python kmeans_test.py
	#python movielens_test.py

get_data: data data/ml-100k.zip

data:
	mkdir -p data

data/ml-100k.zip:
	cd data && wget http://files.grouplens.org/datasets/movielens/ml-100k.zip && unzip ml-100k.zip
