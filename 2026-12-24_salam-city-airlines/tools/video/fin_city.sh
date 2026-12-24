cd /tmp/claude-0/s/000635512905/scratchpad/vid
python3 -c "
from film_city import *
render(frame,694/24,806/24,V+'out/citym')"
ffmpeg -y -v error -i out/city.mkv -i out/citym.mkv -i out/cityb.mkv -i out/city.wav -filter_complex "[0:v]trim=start_frame=0:end_frame=694,setpts=PTS-STARTPTS[a];[1:v]setpts=PTS-STARTPTS[m];[0:v]trim=start_frame=806:end_frame=1180,setpts=PTS-STARTPTS[a2];[2:v]setpts=PTS-STARTPTS[b];[0:v]trim=start_frame=1350,setpts=PTS-STARTPTS[c];[a][m][a2][b][c]concat=n=5:v=1,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]" -map "[v]" -map 3:a -r 24 -c:v libx264 -preset medium -crf 20 -profile:v high -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -movflags +faststart -shortest out/salam-city.mp4
ffprobe -v error -count_packets -show_entries stream=codec_name,nb_read_packets,duration:format=size -of csv out/salam-city.mp4
