import json
import os

print("This is a playlist. You can upload and custom your own playlist")

# 1. LOAD THE DATA AT STARTUP
DATA_FILE = "playlist_data.json"

if os.path.exists(DATA_FILE):
    with open(DATA_FILE, "r") as file:
        data = json.load(file)
        main_song_list = data.get("main_song_list", [])
        playlist = data.get("playlist", {})
        playlist_names = data.get("playlist_names", [])
else:
    # If the file doesn't exist yet, start fresh
    main_song_list = []
    playlist = {}
    playlist_names = []


while True:
    main_opt = int(input("\nMain menu\n1. Playlist\n2. All Songs\n3. Quit\nEnter your option: ")) # Main menu interface

    if main_opt == 1:
        while True:
            menu_playlist = int(input("\n1. Show playlist\n2. Edit/create playlist\n3. Quit\nEnter your option: ")) # Playlist interface

            if menu_playlist == 1:
                print("\nChoose playlist you want to see:")
                for i in range (0, len(playlist_names)):
                    print(f"{i+1}. {playlist_names[i]}")
                playlist_choice = int(input("Enter playlist option (in number): "))
                print(playlist[playlist_names[playlist_choice - 1]])

            elif menu_playlist == 2:
                menu_edit_create = int(input("\n1. Edit\n2. Create\nEnter your option: ")) # Edit/create playlist interface

                if menu_edit_create == 1:
                    print("\nChoose playlist you want to edit:")
                    for i in range (0, len(playlist_names)):
                        print(f"{i+1}. {playlist_names[i]}")
                    playlist_choice = int(input("Enter playlist option (in number): "))

                    print("All songs:")
                    for i in range (0, len(main_song_list)):
                        print(f"{i+1}. {main_song_list[i]}")

                    while True:
                        add_song = int(input("Enter song number (-1 to quit): "))
                        if add_song == -1:
                            break
                        playlist[playlist_names[playlist_choice - 1]].append(main_song_list[add_song - 1])

                if menu_edit_create == 2:
                    while True:
                        playlist_name = input("What is your playlist name?\n")
                        playlist[playlist_name] = []
                        playlist_names.append(playlist_name)
                        break
            else:
                break

    elif main_opt == 2:
        while True:
            menu_all_songs = int(input("\n1. Add song\n2. See all songs\n3. Quit\nEnter your option: ")) # All songs interface

            if menu_all_songs == 1:
                while True:
                    song_name = input("Enter song's name (-1 to quit): ")
                    if song_name == '-1':
                        break
                    main_song_list.append(song_name)

            elif menu_all_songs == 2:
                print("")
                for i in range (0, len(main_song_list)):
                    print(f"{i+1}. {main_song_list[i]}")
                #print(main_song_list)
            
            elif menu_all_songs == 3: # Quit Program
                break

    elif main_opt == 3:
        # 2. SAVE THE DATA BEFORE QUITTING
        data_to_save = {
            "main_song_list": main_song_list,
            "playlist": playlist,
            "playlist_names": playlist_names
        }
        with open(DATA_FILE, "w") as file:
            json.dump(data_to_save, file, indent=4)
            
        print("\nData saved successfully. Goodbye!")
        break # Ends the program