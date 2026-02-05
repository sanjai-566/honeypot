#!/usr/bin/env python3

# Group Members
# * SANJAI (U21CC038)
# * SARAVANAN (U21CC039)
# * HARIVIKAS (U21CC019)
# * HARIHARAN (U21CC018)
# * CS - 10
# * Honeypot Project – Information Security

import sys
import socket
import time
import atexit
from termcolor import colored
from _thread import start_new_thread

# Initialize variables
user_dict = 0
server_lstnr = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

def exit_handler():
    print('\n[*] Honeypot is shutting down!')
    server_lstnr.close()

def writeLog(clt, data='', user='', pas=''):
    separator = '=' * 50
    with open('./log.txt', 'a') as fopen:
        fopen.write(
            'Time: %s\nIP: %s\nPort: %d\nData: %s\n'
            % (time.ctime(), clt[0], clt[1], data)
        )
        fopen.write(
            'Username: %s\nPassword: %s\n\n%s\n'
            % (user, pas, separator)
        )

def storeCommands(user_cmd, ip):
    with open('./log.txt', 'a') as fopen:
        fopen.write('%s -> %s\n' % (user_cmd, ip))

def colored_text(r, g, b, text):
    return "\033[38;2;{};{};{}m{} \033[38;2;255;255;255m".format(
        r, g, b, text
    )

def cat_command(file, inp_cmd, c):
    if 'Password.txt' in str(file) and inp_cmd == 7:
        data = (
            "966b28d4f5b0a4e5f996dfededdb13d1c98019e7f16c7032c2a96c161c200922\n"
            "fa51fd49abf67705d6a35d18218c115ff5633aec1f9ebfdc9d5d4956416f57f6\n"
            "582967534d0f909d196b97f9e6921342777aea87b46fa52df165389db1fb8ccf\n"
            "123fd666aa39d376690cfa6570426d3585c188b291bc87acf47b84e3fe822102"
        )
        c.sendall(bytes(data, 'utf-8'))

def commandLS(inp_cmd):
    return [
        'Desktop\t\tDocuments\t\tDownloads\t\tPictures\t\tPublic\t\tVideos\t\tDatabase',
        'confidential.rar',
        'clientinfo.txt',
        'walpaper.jpeg',
        'tree.jpeg\tsnip.jpeg',
        '',
        'transaction.mp4\tvisit.mp4',
        'Password.txt\tAccount_Database'
    ][inp_cmd]

def sendCmds(inp_cmd, c):
    prompts = [
        '\n┌──(root💀admin)-[/home/admin]└─#',
        '\n┌──(root💀admin)-[/home/admin/Desktop]└─#',
        '\n┌──(root💀admin)-[/home/admin/Documents]└─#',
        '\n┌──(root💀admin)-[/home/admin/Downloads]└─#',
        '\n┌──(root💀admin)-[/home/admin/Pictures]└─#',
        '\n┌──(root💀admin)-[/home/admin/Public]└─#',
        '\n┌──(root💀admin)-[/home/admin/Videos]└─#',
        '\n┌──(root💀admin)-[/home/admin/Database]└─#'
    ]
    cmd_prompt = colored_text(255, 0, 0, prompts[inp_cmd])
    c.sendall(bytes(cmd_prompt, 'utf-8'))

def RansomAct(c):
    print("\nRansomware\n")
    danger = colored_text(255, 0, 0, '\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\nDanger💀\n')
    c.sendall(bytes(danger, 'utf-8'))
    c.sendall(bytes(
        colored_text(
            141, 182, 205,
            'Your all activities including IP and Location have been traced. Severe actions would be taken against you.'
        ),
        'utf-8'
    ))
    c.sendall(bytes(
        colored_text(255, 0, 0, '*** FIA CHIEF ***\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n'),
        'utf-8'
    ))
    while True:
        pass

def cmdTerm(user_cmd, c, user_dict):
    if 'exit' in str(user_cmd):
        c.sendall(bytes('Closing terminal...\n', 'utf-8'))
        return -1

    elif 'ls' in str(user_cmd):
        lsdir = colored_text(141, 182, 205, commandLS(user_dict))
        c.sendall(bytes(lsdir, 'utf-8'))
        sendCmds(0, c)

    elif 'cd Desktop' in str(user_cmd):
        user_dict = 1
        sendCmds(1, c)

    elif 'cd Documents' in str(user_cmd):
        user_dict = 2
        sendCmds(2, c)

    elif 'cd Downloads' in str(user_cmd):
        user_dict = 3
        sendCmds(3, c)

    elif 'cd Pictures' in str(user_cmd):
        user_dict = 4
        sendCmds(4, c)

    elif 'cd Public' in str(user_cmd):
        user_dict = 5
        sendCmds(5, c)

    elif 'cd Videos' in str(user_cmd):
        user_dict = 6
        sendCmds(6, c)

    elif 'cd Database' in str(user_cmd):
        user_dict = 7
        sendCmds(7, c)

    elif 'cat Password.txt' in str(user_cmd):
        user_dict = 7
        cat_command('Password.txt', user_dict, c)
        sendCmds(7, c)

    elif 'cd Account_Database' in str(user_cmd) and user_dict == 7:
        user_dict = -1
        RansomAct(c)

    elif 'cd ..' in str(user_cmd) or 'cd ~' in str(user_cmd):
        user_dict = 0
        sendCmds(0, c)

    elif 'whoami' in str(user_cmd):
        c.sendall(bytes(colored_text(255, 0, 0, 'root'), 'utf-8'))
        sendCmds(user_dict, c)

    elif 'install' in str(user_cmd):
        c.sendall(bytes(
            'E: Could not get lock /var/lib/dpkg/lock - open(11:Resource temporarily unavailable)\n',
            'utf-8'
        ))
        sendCmds(user_dict, c)

    else:
        c.sendall(bytes('Command not found', 'utf-8'))
        sendCmds(user_dict, c)

    return user_dict

def charRemove(clt_name):
    return clt_name.decode('utf-8').strip()

# Server configuration
host = '127.0.0.1'
port = 23
default_user = 'admin'
default_pas = 'admin'
display = 'Kali login:'
display1 = 'Password:'

atexit.register(exit_handler)

server_lstnr.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_lstnr.bind((host, port))
server_lstnr.listen(10)

print("Honeypot is running successfully")

def threaded_client(c, addr):
    c.sendall(bytes('Kali GNU/Linux Rolling\n', 'utf-8'))
    c.sendall(bytes(f'({host}) :anonymous\n', 'utf-8'))

    user_dict = 0
    cnt_check = 1

    while True:
        c.sendall(bytes(display, 'utf-8'))
        if cnt_check == 1:
            c.recv(1024)
            cnt_check = 2

        clt_name = c.recv(1024)
        c.sendall(bytes(display1, 'utf-8'))
        clt_pass = c.recv(1024)

        clt_name = charRemove(clt_name)
        clt_pass = charRemove(clt_pass)

        writeLog(addr, addr, clt_name, clt_pass)

        if 'admin' in str(clt_name) and 'admin' in str(clt_pass):
            c.sendall(bytes('You are getting in the system.\n', 'utf-8'))
            sendCmds(0, c)

            while True:
                user_cmd = charRemove(c.recv(1024))
                storeCommands(user_cmd, addr)
                user_dict = cmdTerm(user_cmd, c, user_dict)
                if user_dict == -1:
                    break
            break
        else:
            c.sendall(bytes('Authentication Failed\n', 'utf-8'))
            c.close()
            break

while True:
    getClt, addr = server_lstnr.accept()
    print(f'Connection from {addr[0]}:{addr[1]}')
    start_new_thread(threaded_client, (getClt, addr))
