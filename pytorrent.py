# Open & validate torrent file Read in binary mode. use bencode parser if ! valid torrent → exit.
# If it succeeds, extract info dict and calculate info_hash.
# Get file names, lengths, piece length, and pieces hashes.
# Get tracker URL(s) from announce or announce-list.
# Start downloading (conceptually)
# Contact tracker → get list of peers.
#Connect to peers → handshake → exchange bitfield.
#Request pieces → verify using SHA1 hash → write to disk.
#Keep track of downloaded bytes, progress, speed.
#4. How to wait / manage progress
#Use a loop that iterates over active connections.
#Check piece completion.
#Sleep a small interval in each iteration to avoid busy waiting.
#Update progress in CLI during each iteration.
#Hint: Python threads or async can help you keep CLI responsive while downloading.
#First: open & parse torrent + print metadata.
#Next: connect to tracker and get peers.
#Then: request pieces and write to disk.



import torrent 
import os
import sys

def main():
    if len(sys.argv) != 3:
        print("This is How you Sturcture a command here ->")
        sys.exit("(Program_Name Action File/Location)")

    #adds command calls a fuction to check for files if its torrent file
    if sys.argv[1] == "add":
        if not sys.argv[2].endswith(".torrent"):
            sys.exit("You Need to add a torent file after the add commad!!!")
        file_location = sys.argv[2]
        torrent.try_dowloading(file_location)

if __name__ == "__main__":
    main()