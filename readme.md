# Compile Time Lapse

## Overview

This program was designed take a file containing jpg images that you
want to compile into a time-lapse
## Date Class

The Date class represents the date whose associated image files are the
ones you want to compile, and has 6 attributes
### Attributes

- **date_folder:** The directory containing the source images
- **image_files:** A list sorted by time-stamp from directory
- **has_mp4:** A Boolean that indicates whether an MP4 file already exists
- **height and width:** The dimensions of the first image - needed to set dimensions
of mp4 file
- **save_file:** The name of the created mp4 file

## get_timelapse()

Takes in one optional fps parameter that gives the option to change the fps of the mp4
file. It iterates through each jpg file and uses OpenCV's VideoWriter object
to write each frame of the new mp4. It raises an IOError if the VideoWriter object fails to open
## Example 
Suppose you have a folder named "2026-10-14" that contains a jpg files you want to convert
into an mp4 timelapse
```python
"""
All of this assumes your date folder contains jpg image files whose names are
date-and-time-stamps and are the only thing stored in your date folder
"""
from CompileTimeLapse import Date

#first input the folder name into the constructor and store the object
date = Date("2026-10-14")
#then call get_timelapse() on the object you just created 
date.get_timelapse()
#this compiles the mp4 time-lapse
"""
date.date_folder: String that represents the name of the date folder **NOT DIRECTORY**
It will look like '2026-10-14' NOT 'D://2026-10-14'

date.image_files: list of jpg file names sorted by timestamp

date.has_mp4: Boolean representing whether or not the date folder already contains an mp4

date.height, date.width: ints representing the dimension of your image files

date.save_file: String representing the name of your created mp4 time-lapse
"""
```