import cv2 as cv #OpenCV
import numpy as np
import os #allows us to interact with the operating system

class Date:
    """
    :date_folder: str directory for the desired date
    :image_files: list of image file names ex - [skysphere_2026-10-14T00-12-42.jpg,...]
    :save_file: str name of mp4 ex - "skysphere_2026-10-14T00-00-04_to_skysphere_2026-10-14T23-50-04"
    format should be f'{first_image_name}_to_{last_image_name}'
    """

    def __init__(self, date_folder):
        self.date_folder = date_folder

        self.image_files = list(sorted(os.listdir(date_folder))) #list of image names

        self.has_mp4 = any(im_name.endswith('.mp4') for im_name in self.image_files)

        first = str(self.image_files[0])
        first_im = cv.imread(os.path.join(date_folder, first))
        self.height, self.width, _ = first_im.shape #need dimensions of image for mp4

        #concatenate first and last image names for the final mp4 file name
        indx1 = first.index('.jpg')
        first = first[:indx1]
        last = self.image_files[len(self.image_files)-1]
        indx2 = last.index('.jpg')
        last = last[:indx2]
        mp4_name = first + "_to_" + last + ".mp4"

        self.save_file = str(os.path.join(date_folder, mp4_name)) #mp4's name


    def get_timelapse(self, fps=24):
        """
        :post: compiles jpg images in date_folder into mp4 file then saved to output_file
        """
        if not self.has_mp4:

        # We need a VideoWriter object to build the mp4 frame by frame
            fourcc = cv.VideoWriter_fourcc(*'mp4v')
            video = cv.VideoWriter(self.save_file, fourcc, fps, (self.width, self.height))
            if not video.isOpened():
                raise IOError("Couldn't open video writer")

            for filename in self.image_files:
                full_path = str(os.path.join(self.date_folder, filename))
                frame = cv.imread(full_path)
                video.write(frame)
            self.image_files.append(self.save_file)

            video.release()
            cv.destroyAllWindows()
        else:
            print("This date already has a corresponding timelapse")


