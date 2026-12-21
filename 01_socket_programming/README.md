# Socket programming

Python socket servers and clients: a multi-client chat room, a file split across storage servers, a networked tic-tac-toe game, and an FTP version of the split-file store.

## Index

| # | Task | Answer | Status |
|---|---|---|---|
| 1 | A chat room lets two or more people send messages to everyone in the room. | [`PS01/chat_room_server.py`](PS01/chat_room_server.py), [`PS01/client.py`](PS01/client.py) | Not run here |
| 2 | A user stores a file on a main server, which splits it into two or more fragments and stores each on a separate storage server. | [`PS02/main_server.py`](PS02/main_server.py), [`PS02/storage_server.py`](PS02/storage_server.py), [`PS02/client.py`](PS02/client.py), [`FTP/ftp_server.py`](FTP/ftp_server.py) | Not run here |
| 3 | Develop a distributed tic-tac-toe game with threads and socket streams. | [`PS03/server.py`](PS03/server.py), [`PS03/client.py`](PS03/client.py) | Not run here |

3 tasks; 3 have an answer in this folder.

## Tasks

### 1

A chat room lets two or more people send messages to everyone in the room. Set up a chat-room server and let multiple clients connect to it with socket programming; the server and clients should run on different machines.

**Answer:** [`PS01/chat_room_server.py`](PS01/chat_room_server.py), [`PS01/client.py`](PS01/client.py)

### 2

A user stores a file on a main server, which splits it into two or more fragments and stores each on a separate storage server. When the client retrieves the file, the main server collects the fragments from the storage servers and returns them as one file.

**Answer:** [`PS02/main_server.py`](PS02/main_server.py), [`PS02/storage_server.py`](PS02/storage_server.py), [`PS02/client.py`](PS02/client.py), [`FTP/ftp_server.py`](FTP/ftp_server.py)

### 3

Develop a distributed tic-tac-toe game with threads and socket streams. The server accepts connections from every two players to form a session; each session is a thread that talks to both players and decides the game status. The first player gets token X and the second token O; the server tells each player its token and then runs the game loop (see the flow chart in the worksheet).

**Answer:** [`PS03/server.py`](PS03/server.py), [`PS03/client.py`](PS03/client.py)

## Notes

- The worksheet numbers the second and third tasks both as 2; they are numbered 1–3 here.
- The FTP worksheet and my answer sheets were Google Docs and are not included.

## Files

- [`PS01/`](PS01/): chat-room server and client
- [`PS02/`](PS02/): main server, storage server and client for the split file; `dummy_file.txt` is a sample upload
- [`PS03/`](PS03/): tic-tac-toe server (one thread per session) and client
- [`FTP/`](FTP/): the split-file store built on FTP: a main server, two storage servers and a client, with its own [`README.md`](FTP/README.md)

## Documents

- [`worksheet.pdf`](worksheet.pdf): the problem sheet

## Run

- `python <server>.py` in one terminal, then the client(s) in others. The FTP version reads its settings from [`FTP/.env`](FTP/.env) (placeholder values; fill in your own).
