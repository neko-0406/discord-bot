import json
from typing import Any, Final

# 設定ファイルのキー
TWITTER_IMAGE_CHANNEL_ID: Final[str] = "twitter_image_channel_id"
TEST_SERVER_ID: Final[str] = "test-server_id"

class Setting:
    def __init__(self, config_load_obj: dict, default_values: dict) -> None:
        self.twitter_image_channel_id: int | None = config_load_obj.get(TWITTER_IMAGE_CHANNEL_ID, default_values.get(TWITTER_IMAGE_CHANNEL_ID, None))
        self.test_server_id: int | None = config_load_obj.get(TEST_SERVER_ID, default_values.get(TEST_SERVER_ID, None))

# botの設定を管理するクラス
class SettingManager:
    # botの設定を管理するクラス
    def __init__(self, file_path: str) -> None:
        # 設定ファイルのパス
        self.file_path: str = file_path
        # 設定をロードする
        settings: dict | None = self.load_settings()
        # 設定がロードできなかった場合はデフォルト値を使用する
        if settings is None:
            self.settings: Setting = Setting({}, {})
        else:
            self.settings: Setting = Setting(settings, {})

    # 設定をロードする
    def load_settings(self) -> dict | None:
        try:
            with open(self.file_path, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"設定ファイルが見つかりません: {self.file_path}")
            return None
        except json.JSONDecodeError:
            print(f"設定ファイルの読み込みに失敗しました: {self.file_path}")
            return None

    # 設定を保存する
    def save_settings(self) -> None:
        with open(self.file_path, 'w') as f:
            json.dump(self.settings, f, indent=4)

    # 設定を取得する
    def get(self, key, default=None) -> Any:
        if self.settings is None:
            return default
        return getattr(self.settings, key, default)

    # 設定を変更する
    def set(self, key, value):
        if self.settings is None:
            self.settings = Setting({}, {})
        setattr(self.settings, key, value)
        self.save_settings()