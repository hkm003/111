# script for testing pfs abilities
# also by m3

from pathlib import Path
import os

# вводим переменные для удобства

files = ()
path = './files'
count = 0

# создаем окно для ввода названия файлов

files = input('\nEnter names of files separated by space:\nFormat - name.ext\n').split()

# вносим корректные файлы в список для дальнейшего переноса в отведенную директорию

for file in files:
    if file.split('.')[-1] == file:
        print (file, 'was skipped.')
    else:
        count += 1
        a = os.path.join(path, file)
        Path(a).touch()

# выводим финальное сообщение

if count == 1:    
    print(count, ' file has been successfully added to "/files" directory. Please re-start the script.')
else:
    print(count, ' files have been successfully added to "/files" directory. Please re-start the script.')
    