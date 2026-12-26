import os
import shutil


count = 0
#フォルダ名、フォルダに入れたい拡張子を指定する。
EXTENSION_MAP = {
    "画像": [".jpg", ".jpeg", ".png",".heic", ".heif"],
    "画像その他":[".bmp", ".webp", ".svg", ".avif", ".tif", ".tiff", ".ico",".raw", ".cr2", ".nef", ".arw", ".dng"],
    "gif":[".gif"],
    "動画": [".mp4", ".mov", ".avi", ".mkv", ".wmv", ".webm",".flv", ".m4v", ".mpg", ".mpeg", ".3gp",],
    "音声": [".mp3", ".wav", ".flac", ".m4a", ".aac", ".ogg",".opus", ".wma", ".aiff", ],
    "MIDI":[".mid", ".midi"],
    "pdf": [".pdf"],
    "文書": [".doc", ".docx", ".txt"],
    "マークダウン":[".md"],
    "excel_csv": [".xls",".xlsx",".xlsm",".csv"],
    "スライド":[".ppt",".pptx"],
    "zipフォルダ":[".zip"],
    "圧縮ファイル": [".rar", ".7z", ".tar", ".gz", ".tgz",".bz2", ".xz", ".lzh", ".zst", ".cab",],
    "インストーラー・ディスク": [".msi", ".msix", ".dmg", ".pkg",".deb", ".rpm", ".appimage", ".apk", ".iso", ".img",],
    "EXEファイル":[".exe"],
    "プログラム・設定": [
        ".py", ".ipynb", ".js", ".ts", ".jsx", ".tsx",
        ".html", ".htm", ".css", ".scss",
        ".json", ".xml", ".yaml", ".yml", ".toml", ".ini",
        ".sql", ".sqlite", ".db",
        ".c", ".cpp", ".h", ".cs", ".java", ".go", ".rs", ".rb", ".php", ".swift", ".kt",
        ".bat", ".ps1", ".sh",],
    "デザイン・3D": [".psd", ".ai", ".eps", ".indd", ".fig", ".xd", ".sketch",".blend", ".obj", ".fbx", ".stl", ".glb", ".gltf", ".3mf",],
    "フォント": [".ttf", ".otf", ".woff", ".woff2",],
    "Unitypackages":[".unitypackage"]
}



def distribute_file(target_dir,count,EXTENSION_MAP):
    for filename in os.listdir(target_dir):
        file_path = os.path.join(target_dir, filename)
        # ディレクトリはスキップ
        if os.path.isdir(file_path):
            continue
        if os.path.abspath(file_path) == os.path.abspath(__file__): #このスクリプト自身はスキップ
            continue
        # 拡張子を取得
        extension = os.path.splitext(filename)[1].lower()
        
        #EXTENSION_MAPを繰り返す
        for folder_name, extensions in EXTENSION_MAP.items():
            
            #拡張子でふりわける
            if extension in extensions:
                
                # 保存先フォルダがなければ作成
                folder_path = os.path.join(target_dir, folder_name)
                if not os.path.exists(folder_path):
                    os.makedirs(folder_path)
                    print(f"フォルダを作成しました: {folder_name}")
                
                
                # ファイルを移動
                destination = os.path.join(folder_path, filename)
                
                #重複してない場合のみ
                if os.path.exists(destination):
                    print(f"フォルダ内に同名ファイルがあるため、スキップされました：{filename}")
                else:
                    try:
                        shutil.move(file_path, destination)
                        print(f"移動: {filename} → {folder_name}")
                        count += 1
                    except Exception as e:
                        print(f"エラー: {filename} - {e}")
                        
                #ループを抜ける
                break
                        
    print(f"{count}個のファイルを移動しました。")



if __name__ == "__main__":
    # 整理対象のディレクトリパス
    print("※ 実行する前にEXTENSION_MAPの中身を確認しカスタマイズすることを推奨します。")
    print(r"指定するパスの例 -【C:\Users\username\Downloads】")
    target_dir =input("整理したいフォルダのパスを入力してください:")    #例　C:\Users\username\Downloads
    print(f"フォルダを整理します: {target_dir}")
    distribute_file(target_dir,count,EXTENSION_MAP)