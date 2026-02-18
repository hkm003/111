# by hkm003, also known as ******

# не забудь создать наряду с файлом две директории:
# "files" & "directories"

import os
import shutil

# присваеваем переменные путям (/files - неотсортированные файлы; /directories - директории с расширениями)

dirs_path = './directories'
files_path = './files'

# добавляем неотсортированные файлы в список "filenames"

filenames = os.listdir(files_path)
extensions = []

# отделяем расширения файлов от их названий

for filename in filenames:
    extension = filename.split('.')[-1]
    extensions.append(extension)

# создаем список расширений
    
extensions = list(set(extensions))

# создаем директории для файлов одного расширения

for extension in extensions:
    os.makedirs(os.path.join(dirs_path, extension), exist_ok = True)

# переносим файлы в одноименную для расширения директорию

for filename in filenames:
    ext = filename.split('.')[-1]
    fp = os.path.join (files_path, filename)
    dp = os.path.join (dirs_path, ext)
    shutil.move (fp, dp)