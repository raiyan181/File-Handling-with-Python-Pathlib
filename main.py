from pathlib import Path

def fileAndFolders():
    path = Path('')
    items = list(path.rglob('*'))
    for i, items in enumerate(items):
        print(f'{i+1} : {items}')


def createFile():
    try:
      fileAndFolders()
      name = input('enter file name: ')
      p = Path(name)
      if not p.exists():
       with open(p, 'w') as fs:
           data = input('enter your data in your desired file: ')
           fs.write(data)
           print('FILE CREATED SUCCESSFULLY !')
      else:
          print('FILE ALREADY EXISTS !?')
    except Exception as err:
       print(f'sorry! an error occurred as : {err}')

def readfile():
    try:
      fileAndFolders()
      name = input('enter the file name')
      p = Path(name)
      if p.exists() and p.is_file():
          with open(p, 'r') as fs:
              data = fs.read()
              print(data)
              print('FILE SUCCESSFULLY READ !')
      else:
        print('the file does not exists !?')
    except Exception as err:
        print(f'sorry, an error occurred as : {err}')
def updateFile():
    try:
        fileAndFolders()
        name = input('enter your file name you want to update: ')
        p = Path(name)
        if p.exists() and p.is_file():
            print('Press 1 for renaming the file')
            print('press 2 for overwriting the data of the file')
            print('press 3 for appending the data of the file')
            response = int(input('enter your choice: '))
            if response == 1:
                name2 = input('enter the new name of the file: ')
                p2 = Path(name2)
                p.rename(p2)
                print('RENAMED SUCCESSFULLY!')
            elif response == 2:
                with open(p, 'w') as fds:
                    data = input('enter your data to overwrite the existing data: ')
                    fds.write(data)
                    print('FILE UPDATED SUCCESSFULLY !')
            elif response == 3:
                with open(p, 'a') as fs:
                    data = input('enter your data to append with the existing data: ')
                    fs.write(" "+data)
                    print('FILE UPDATED SUCCESSFULLY !')
    except Exception as error:
        print(f'sorry, an error occurred as : {error}')
def deleteFile():
    try:
        fileAndFolders()
        name = input('enter the file name you want to delete: ')
        p = Path(name)
        if p.exists() and p.is_file():
            p.unlink()
            print('FILE DELETED SUCCESSFULLY !')
        else:
            print('file does not exists !?')
    except Exception as error:
        print(f'sorry, an error occurred as : {error}')


print('Press 1 for creating file')
print('press 2 for reading file')
print('press 3 for updating file')
print('press 4 for deletion file')
check = int(input('enter you choice: '))
if check == 1:
    createFile()
elif check == 2:
   readfile()
elif check == 3:
    updateFile()
elif check == 4:
    deleteFile()