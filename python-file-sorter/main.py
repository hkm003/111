# python-file-sorter [ver 0.2]
# by hkm003, also known as ******

import os
import os.path
import shutil
import subprocess


# присваеваем переменные путям (/files - неотсортированные файлы; /directories - директории с расширениями)

dirs_path = './directories'
files_path = './files'

# проверяем на наличие необходимых директорий

if os.path.exists (dirs_path) and os.path.exists (files_path):
    
    # проверяем на наличие файлов для сортировки в соответствующей директории
    
    if os.listdir(files_path):
        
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

        # переносим файлы в одноименную для расширений директории

        for filename in filenames:
            ext = filename.split('.')[-1]
            fp = os.path.join (files_path, filename)
            dp = os.path.join (dirs_path, ext)
            shutil.move (fp, dp)
        
        # выводим сообщение об успехе
        
        print('\nFiles have been successfully sorted.\n')
    
    else:
        
        # в случае отсутствия каких-либо файлов в соответствующей директории - 
        # - запуск скрипта для создания файлов с разными расширениями.
        
        print('\nIt seems like there are no files in "/files" directory.\nWanna make some?')
        
        def choice():
            var = input('\n( y / n )\n').lower()
            if var == 'y':
                subprocess.run(['python', 'script.py'])
                exit(1)
            elif var == 'n':
                exit(1)
        while True:
            choice()

# добавление недостающих директорий
            
elif os.path.exists(files_path):
    
    os.mkdir(dirs_path)
    
    print ('\nMissing directory has been successfully created. Please re-start the script.\n')

elif os.path.exists(dirs_path):
    
    os.mkdir(files_path)
    
    print ('\nMissing directory has been successfully created. Please re-start the script.\n')
    
else:
    
    os.mkdir(dirs_path)
    os.mkdir(files_path)
    
    print ('\nMissing directories have been successfully created. Please re-start the script.\n')
