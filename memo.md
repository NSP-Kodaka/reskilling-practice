【GitHubアカウント】
メール：会社メール
Pass：PCと同じ

https://github.com/NSP-Kodaka/reskilling-practice.git



【Git更新手順】
①Visual Studio Codeで以下コマンドを実行する。
　git checkout -b 任意のブランチ名

※Switched to a new branch '任意のブランチ名'
　と表示されればOK。
　fatal: a branch named '任意のブランチ名' already exists
　と出た場合は、既に同じ名称でチェックアウトされているので、-bを除くか、名称を変更する。

②更新をかける。

③VS Codeで以下コマンドをそれぞれ1行ずつ実行する。
　git add .
　git commit -m "ここに更新内容を記載"
　git push -u origin ①で指定した任意のブランチ名

④remote に表示されているURLにブラウザでアクセスし、「Create pull request」をクリックする。

⑤次の画面で、「Merge pull request」をクリックする。その後、「Confirm merge」をクリックする。

⑥VS Codeで以下コマンドをそれぞれ1行ずつ実行する。
　git checkout main
　git pull

⑦git log --onelineを実行し、編子内容が反映されていればOK



【注意事項】
①変更内容をpushしないとローカルに情報が残ったままで本番環境に適用されない。変更を適用する場合は、必ずpushuすること。

②PCが壊れたらpushしてない分は全て消えるので、定期的に、最長でも1日の終わりにはpushすること。

③リモート先の情報は誰でも閲覧可能なため、APIキーや認証情報、.envファイル等は絶対にpushしないこと。

④pushしたくないファイルは.gitignoreに記述する。フォルダパス/ファイル名いずれも可。ワイルドカード使用可能。





