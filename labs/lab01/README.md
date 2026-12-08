## Лабораторная работа 1 - Git
### 2. Ход выполнения работы

#### 2.1. Создание локального репозитория

```bash
git init
```

Результат:

```
Initialized empty Git repository in /Users/ira/Desktop/programming-technologies/.git/
```

#### 2.2. Создание коммита

```bash
git add .
git config --global user.name "urlwiq"
git config --global user.email "ira.gyrbovetskaia@gmail.com"
git commit -m "Initial commit"
git log
```

Результат:

```
[main (root-commit) a1b2c3d] Initial commit
 2 files changed, 2 insertions(+)
 create mode 100644 README.md
 create mode 100644 main.py
```

#### 2.3. Добавление удалённого репозитория

```bash
git remote add origin git@github.com:urlwiq/programming-technologies.git
git remote -v
```

Результат:

```
origin	git@github.com:urlwiq/programming-technologies.git (fetch)
origin	git@github.com:urlwiq/programming-technologies.git (push)
```

#### 2.4. Отправка коммитов в удалённый репозиторий

```bash
git push -u origin main
```

Результат:

```
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```

### 3. Результат

![im02.png](/images/lab01/im02.png)