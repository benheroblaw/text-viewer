import averylib, traceback, datetime, os, re, platform

dt = datetime.datetime.now()
logName = datetime.datetime.now().strftime("%m-%d-%Y_%H-%M-%S_session.log")

log_list = list()
log_list.append("Running on " + platform.platform())
log_list.append("")
averylib.writefile(f'./logs/{logName}', '\n'.join(log_list))

def log(log=""):
    """Add a log"""
    dt = datetime.datetime.now()
    log_list.append(dt.strftime(f"%H:%M:%S:{str(round(dt.microsecond / 1000)).zfill(3)} - {log}"))
    if not os.path.exists("./logs"):
        os.makedirs("./logs")
    averylib.writefile(f'./logs/{logName}', '\n'.join(log_list))

def crash_log():
    log_list.append(averylib.ErrorLog)


def Error():
    """Should handle any error."""
    # try:
    ErrorScreen()
    print("(" + ErrorLog() + ")")
    input()
    exit()

def ErrorScreen():
    """Prints a screen that tells you an exception has occurred"""
    averylib.clear()
    print(averylib.AnsiCode("0;1;31") + "An uncaught exception has occurred!" + averylib.AnsiCode("0"))
    traceback.print_exc();
    print()
    averylib.print_bold("Please send this crash report to benheroblaw!")

def ErrorLog():
    """Writes the exception to a file"""
    if not os.path.exists("./logs"):
        os.makedirs("./logs")
    os.remove("./logs/current_session.log")
    logName = datetime.datetime.now().strftime("%m-%d-%Y_%H-%M-%S_crashreport.log")
    logContents = "An uncaught exception has occurred!\n" + traceback.format_exc().strip() + '\n\nPlease send this crash report to benheroblaw!'
    logContents = logContents.replace("./", "")
    logContents = re.sub("/home/\\w*/.local/share/bhrobla/", "(default location)", logContents)
    logContents = re.sub("/home/\\w*/", "~/", logContents)
    logContents = re.sub("/Users/\\w*/".replace("/", "\\\\"), "~/", logContents)
    log_list.append("")
    dt = datetime.datetime.now()
    log_list.append(dt.strftime(f"%H:%M:%S:{str(round(dt.microsecond / 1000)).zfill(3)}"))
    for num, name in enumerate(logContents.splitlines()):
        log_list.append(name)

    averylib.writefile(os.path.join(os.path.abspath('.'), 'logs', logName), '\n'.join(log_list))

    return f"Crash report has been saved to '{os.path.abspath(os.path.join(".", "logs", logName))}'"