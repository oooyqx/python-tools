import os
from pydub import AudioSegment
from pydub.effects import normalize

# 定义音频标准化的目标峰值 (单位：分贝)
TARGET_DBFS = -0.3

# 定义音频处理函数
def normalize_audio_in_place(folder_path):
    for root, _, files in os.walk(folder_path):
        for file in files:
            if file.endswith(('.mp3', '.wav', '.flac', '.ogg', '.aac')):
                file_path = os.path.join(root, file)

                try:
                    # 加载音频文件
                    audio = AudioSegment.from_file(file_path)

                    # 获取当前音频的平均音量 (dBFS)
                    current_dbfs = audio.dBFS

                    # 计算需要的增益以达到目标峰值
                    gain = TARGET_DBFS - current_dbfs

                    # 调整音量
                    normalized_audio = audio.apply_gain(gain)

                    # 覆盖保存标准化后的音频
                    normalized_audio.export(file_path, format="wav")
                    print(f"Normalized: {file}")
                except Exception as e:
                    print(f"Error processing {file}: {e}")

# 主程序入口
if __name__ == "__main__":
    folder_path = input("请输入音频文件夹路径：").strip()
    if os.path.exists(folder_path):
        normalize_audio_in_place(folder_path)
        print("音频标准化处理完成！")
    else:
        print("指定的文件夹路径不存在，请检查后重试。")
    input("\n按回车键退出...")
