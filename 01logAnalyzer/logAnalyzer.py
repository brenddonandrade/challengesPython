import re

def read_log(log_file):
	try:
		file = open(log_file, 'r')
		file.close()
	except FileNotFoundError as e:
		print('File not open. Error: ', e)	

read_log('boot.')
