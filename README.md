# sql2excel 
sql文の入ったfileを読み込み結果をexcelにする python のプログラム。
ランキングの帳票作成に使用するが、ランキング以外でも使用することはかのうである。

## 使用方法
コマンドラインから<br>
```shell
python sql2excel sqlfile template.xlsx
```
input directory に sql ファイルを置いておく。またtemplate file(列幅などを設定したexcel file)
output directory に　sql のfile名と同じ名前の xlsx ファイルができる。
## directory構成 と git 管理

sql2excel/ (this directory) <br>
│  README.md   (this file)<br>
│  sql2excel.py (this program)<br>
│  config.ini (connection stringなどの設定)git 管理外<br>
│  config.example.ini (connection stringなどの設定)<br>
│  execute.ps1 - batch file(git管理外)<br>
│  .gitignore<br>
├─input/ 実際に使うsqlを入れる<br>
├─output/出力のexcelが入る (git管理外)<br>
└─samplesql/ git 管理下<br>

## config.ini
serverの接続文字列を　config.iniに書いておく。
localhost の場合<br>
[database]
connection_string = DRIVER={ODBC Driver 18 for SQL Server};SERVER=localhost;DATABASE=sw;Trusted_Connection=yes;TrustServerCertificate=yes;
<br><br>remoteのserverに接続する場合。<br>
[database]
connection_string = DRIVER={ODBC Driver 18 for SQL Server};SERVER=SERVER;DATABASE=sw;UID=sw;PWD=your_password;TrustServerCertificate=yes;
