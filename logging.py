import averylib, traceback, datetime, os, re, platform

log_list = list()
log_list.append("Running on " + platform.platform())
log_list.append("")

def log(log=""):
    """Add a log"""
    dt = datetime.datetime.now()
    log_list.append(dt.strftime(f"%H:%M:%S:{str(round(dt.microsecond / 1000)).zfill(3)} - {log}"))

def crash_log():
    log_list.append(averylib.ErrorLog)


def Error():
    """Should handle any error."""
    try:
        ErrorScreen()
        print("(" + ErrorLog() + ")")
        print()
        input('Exit > ')
        print("Exiting...")
        exit()
    except KeyboardInterrupt: print("Exiting..."); exit()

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
    logName = datetime.datetime.now().strftime("%m-%d-%Y_%H-%M-%S_crashreport.log")
    logContents = "An uncaught exception has occurred!\n" + traceback.format_exc().strip() + '\n\nPlease send this crash report to benheroblaw!'
    logContents = logContents.replace("/.local/share/bhrobla/", "/(default location)/")
    logContents = re.sub("/home/\\w*/", "~/", logContents)
    logContents = re.sub("/Users/\\w*/".replace("/", "\\\\"), "~/", logContents)
    log_list.append("")
    dt = datetime.datetime.now()
    log_list.append(dt.strftime(f"%H:%M:%S:{str(round(dt.microsecond / 1000)).zfill(3)}"))
    for num, name in enumerate(logContents.splitlines()):
        log_list.append(name)

    averylib.writefile(os.path.join(os.path.abspath('.'), 'logs', logName), '\n'.join(log_list))

    return f"Crash report has been saved to '{os.path.abspath(os.path.join(".", "logs", logName))}'"