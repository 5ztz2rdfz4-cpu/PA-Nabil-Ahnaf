cd /tmp/claude-0/s/000635512905/scratchpad/vid
python3 film_city.py render
ffmpeg -y -v error -i out/city.mkv -i out/city.wav -map 0:v -map 1:a -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -r 24 -c:v libx264 -preset medium -crf 20 -profile:v high -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -movflags +faststart -shortest out/salam-city.mp4
ffprobe -v error -count_packets -show_entries stream=codec_name,nb_read_packets,duration:format=size -of csv out/salam-city.mp4
