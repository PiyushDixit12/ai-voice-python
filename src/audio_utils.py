from pydub import AudioSegment

def convert_to_mp3(input_file, output_file, bitrate="192k"):
    audio = AudioSegment.from_file(input_file)
    audio.export(output_file, format="mp3", bitrate=bitrate)
    return output_file

def add_pause(input_file, output_file, pause_ms=1000):
    audio = AudioSegment.from_file(input_file)
    silence = AudioSegment.silent(duration=pause_ms)
    new_audio = audio + silence
    new_audio.export(output_file, format="wav")
    return output_file
