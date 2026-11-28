# DUDYK–SF — наукова записка

Етап S01: розділ 1 «Мотивація та мета дослідження» завершено; розділи 2–7 і додаток залишаються тезами. Основний текст перенесено з погодженого пакета Dudyk_SF_S01_LaTeX.zip. Параметр showplan у main.tex керує показом тез. Нового огляду літератури чи розрахунків на цьому етапі не виконували.

## Походження
База: revision/ijf-round1, f10e2ec25a6ac38fec60dffd75fb520c2e3ca510. Рукопис IJF та його український переклад не змінюються.

## Збирання
У каталозі research/sf-note відкрийте main.tex у TeXstudio та використовуйте XeLaTeX (двічі). Потрібні DejaVu Serif, DejaVu Sans, DejaVu Sans Mono та пакети fontspec, polyglossia. Або в PowerShell:
    xelatex -interaction=nonstopmode -halt-on-error main.tex
    xelatex -interaction=nonstopmode -halt-on-error main.tex

## Одноразовий імпорт рисунків і доказових даних
Поточний розділ компілюється без рисунків. Шість PNG та чотири файли evidence містяться в оригінальному Dudyk_SF_S01_LaTeX.zip, SHA-256 a6c45c2427b8fd0218ffc722ecbf7ad532b159dbce02df79da75844e0992d896. Через обмеження перенесення локальних бінарних файлів у GitHub їх ще не закомічено. Завантажте ZIP, виконайте Import-SF-Assets.ps1 із параметром -Archive, потім git add research/sf-note/figures research/sf-note/evidence з кореня репозиторію, commit і push. Скрипт перевіряє кожен файл за SHA256SUMS.txt і не переписує змінені файли. Вихідні розрахункові архіви Dudyk_SF_pilot.zip і Dudyk_SF_violation.zip зберігаються окремо. Їхні коди й повні поля поки не перенесено в GitHub.

Робота триває по одному розділу. Наукові результати пілотного розрахунку ще підлягають незалежній верифікації.
