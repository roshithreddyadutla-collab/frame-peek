# frame-peek

Save the first video frame as a PNG thumbnail.

Requires Python 3.9+ and FFmpeg on your PATH. No pip packages needed.

~~~sh
python frame_peek.py input.mp4 preview.png
~~~

Choose a new output filename. Existing files are preserved.
The input must contain the required media track. Processing happens locally.

Released under the Zero-Clause BSD license.
