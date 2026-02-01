from moviepy.video.io.VideoFileClip import VideoFileClip
from pytube import YouTube
import subprocess
from pytubefix import YouTube
from pytubefix.cli import on_progress
from pytube.exceptions import VideoUnavailable, PytubeError
from fastapi.responses import FileResponse
import os

class PytubeService:

    path_downloads = 'Downloads'

    def delete_video(self, file_path):
        try:
            if os.path.exists(file_path):
                os.remove(file_path)
                print(f"Arquivo '{file_path}' excluído com sucesso.")

                print('Processo concluído com sucesso')
            else:
                print(f"Arquivo '{file_path}' não encontrado.")
                print('Processo concluído com exito.')
        except Exception as e:
            print(f"Erro ao excluir o arquivo: {e}")
            print('Processo concluído com exito.')

    def extract_audio(self, video_path, audio_path):
        print("****************************** Extraindo audio ************************")
        print(f"video: {video_path}")

        try:
            video = VideoFileClip(video_path)
            print(video)

            audio = video.audio
            audio.write_audiofile(audio_path)
            print("Áudio salvo com sucesso!")

        except FileNotFoundError:
            print("Arquivo não encontrado", "O vídeo não foi localizado.")
        except Exception as e:
            print("Erro inesperado", f"Ocorreu um erro: {e}")
        finally:
            try:
                video.close()
            except:
                pass

        self.delete_video(video_path)

    def download_video(self, videoUrl, destination_path=path_downloads):
        try:
            yt = YouTube(videoUrl, on_progress_callback=on_progress)
            print(f"Título do vídeo: {yt.title}")

            if not os.path.exists(destination_path):
                os.makedirs(destination_path)

            ys = yt.streams.get_highest_resolution()
            ys.download(destination_path)
            print("Download concluído com sucesso!")

            video_path = os.path.join(destination_path, yt.title + '.mp4')
            audio_path = os.path.join(destination_path, yt.title + '.mp3')

            self.extract_audio(video_path, audio_path)
            return audio_path
        except VideoUnavailable:
            print("Vídeo indisponível", "O vídeo solicitado não está disponível.")
            raise
        except PytubeError as e:
            print("Erro do YouTube", f"Ocorreu um erro com a biblioteca Pytube: {e}")
            raise
        except Exception as e:
            print("Erro inesperado", f"Ocorreu um erro inesperado: {e}")
            raise