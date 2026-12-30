import text, averylib, logging, traceback
from logging import log

def GetLineIndent(text_indent=0):
  """Finds and prints the indent"""

  # just in case
  line_indent = ""

  try:
    line_indent = " " * int(averylib.readline("options.txt", 5))
    line_indent += " " * text_indent
  except: logging.log("error in GetLineIndent: " + traceback.print_exc().strip()); line_indent = ""
  print(line_indent, end="")

# text stuff

def Taimen(file='', path=""):
  """Text display"""

  logging.log("starting taimen...")

  try:
    skipWhitespace = False

    # ooh-hoo-hoo we're doing imports :D
    log("searching for imports...")
    try: file_contents = averylib.readfile(file).splitlines()
    except FileNotFoundError: return
    imported = list()
    for num, i in enumerate(file_contents):
      if i.startswith("IMPORT>") and "ESC>" not in i:
        log("found import!")
        modules = i.replace("IMPORT>", "", 1).split(",")
        file_contents[num] = ""
        for statement in modules:
          if statement != "":
            imported_raw = str()
            # look for a .defs file with
            # specified name
            try:
              imported_raw = averylib.readfile(path + "/" + statement.strip() + ".defs")
              for i in imported_raw.splitlines():
                imported.append(i)
            # look for a .def file with
            # specified name
            except FileNotFoundError:
              try:
                imported_raw = averylib.readfile(path + "/" + statement.strip() + ".def")
                for i in imported_raw.splitlines():
                  imported.append(i)
              # well shit, neither of them are there :P
              except FileNotFoundError:
                print(averylib.AnsiCode("0;1;31") + f"Import \"{statement.strip()}\" not found!" + averylib.AnsiCode("0"))
                print()
                GetLineIndent(); input("Return > ")
                return
    log("adding imports to story...")
    file_contents = imported + file_contents
    log("done with imports")

    try:
      # list of aliases (shares position with formatDefs)
      formatNames = list()
      # what to replace aliases with
      formatDefs = list()
      # number of spaces to add before text
      text_indent = 0

      # for CONFIG>keep_whitespace
      # are we skipping whitespace?
      skipWhitespace = True
      # when to start skipping whitespace
      after_first_line = False
      # set the default nameplate start and nameplate end
      nameplateStart, nameplateEnd = '(', '):'

      # parse and format everything
      log("parsing code...")
      for num, i in enumerate(file_contents):
        # just skip comments
        # full-line comment
        if 'CMT>' in i:
          comment = i[i.find('CMT>'):]
          i = i.replace(comment, "")
          i = i.removeprefix(' ')
          i = i.removesuffix(' ')
        # specified commented area
        if 'CMT<' in i:
          comment = i[i.find('CMT<') : i.find('>')+1]
          i = i.replace(comment, "")
          i = i.removeprefix(' ')

        # set up some variables
        # whether to add a line break after a line
        nobr = False
        # if CONFIG>keep_whitespace
        if not skipWhitespace: nobr = True
        # make text continue without user input
        continue_text = False
        # 'none', 'before', 'after' or 'both'; clears never this line, before, after, or before and after
        clear = 'none'
        # portrait and nameplate
        portrait, nameplate = '<\\none/>', '<\\none/>'

        # set keep_whitespace
        if "CONFIG>keep_whitespace" in i.replace(" ", ""):
          log("keeping whitespace...")
          skipWhitespace = False
          continue
        # set nameplate start
        if "CONFIG>nameplate_start: " in i:
          log("setting nameplate start...")
          nameplateStart_temp = str()
          nameplate_split = list()
          if " " in i:
            nameplate_split = i.split()
            if len(nameplate_split) > 2:
              print(averylib.ansi_code("0;1;33") + f"Warning on line {num+1}: Extra string in nameplate_start" + averylib.ansi_code("0"))
            nameplateStart = nameplate_split[1]
          else:
            print(averylib.ansi_code("0;1;31") + f"Error on line {num+1}: Missing string for nameplate_start" + averylib.ansi_code("0"))
          continue
        # set nameplate end
        if "CONFIG>nameplate_end: " in i:
          log("setting nameplate end...")
          nameplateEnd_temp = str()
          nameplate_split = list()
          if " " in i:
            nameplate_split = i.split()
            if len(nameplate_split) > 2:
              print(averylib.ansi_code("0;1;33") + f"Warning on line {num+1}: Extra string in nameplate_end" + averylib.ansi_code("0"))
            nameplateEnd = nameplate_split[1]
          else:
            print(averylib.ansi_code("0;1;31") + f"Error on line {num+1}: Missing string for nameplate_end" + averylib.ansi_code("0"))
          continue

        # if after the first line and
        if i != '' or i == "" and not skipWhitespace and after_first_line:
          textSpeed = float(averylib.readline("options.txt", 1).replace("text-speed = ", ""))

          # skip formatting if the line is escaped
          if 'ESC>' not in i:

            # adding definitions for strings of format commands
            if "DEF>" in i:
              log("adding definition...")
              disallowed_names = [
                # functions
                "DEF",
                "ESC",
                "CMT",
                "CONT",
                "CLRA",
                "CLRB",
                "ANSI",
                "BLD",
                "BOLD",
                "ITAL",
                "PORT",
                "IMPORT",
                "SPD",
                "NMPLT",
                "INDNT",
                "NOBR",
                # reset
                "RES",
                "RESET",
                # background colors
                "BGWHI",
                "BGRED",
                "BGBLU",
                "BGGRN",
                "BGYLW",
                "BGPNK",
                "BGCYN",
                "BGPUR",
                "BGLME",
                "BGGRY",
                "BGBLK",
                "BGORN",
                # light colors
                "LGRN",
                "LGRY",
                # dark colors
                "DGRY",
                # normal colors
                "RED",
                "BLU",
                "GRN",
                "YLW",
                "PNK",
                "CYN",
                "PUR",
                "WHI",
                "LME",
                "GRY",
                "BLK",
                "ORN",
                # other stuff
              ]

              formatDef = i.replace("DEF>", '', 1).strip()
              i = i.replace(f"DEF>{formatDef}", '')
              if "," in formatDef:
                params = formatDef.split(',', 2)
              elif ":" in formatDef:
                params = formatDef.split(":", 2)
                params[0] += ":"
              else:
                print(
                  averylib.AnsiCode('0;1;31') + f"Error on line {num+1}: No second argument in \"{i}\"; did you miss a comma?" + averylib.ansi_code('0')
                  )
                log("prevented a malformed definition!")
              # make sure the thing has a definition
              if params[0] == "":
                print(averylib.ansi_code("0;1;31") + f"Error on line {num+1}: Missing name for definition" + averylib.ansi_code("0"))
                print()
                log("prevented a malformed definition!")
                break
              # no redefining builtins.
              if params[0].upper().removesuffix(">").removesuffix(":") in disallowed_names:
                print(averylib.AnsiCode("0;1;33") + f"Warning on line {num+1}: Cannot redefine built-in command \"{params[0].upper().removesuffix(">")}>\"" + averylib.AnsiCode("0"))
                print()
                log("tried to redefine a builtin!")
                break
              # add a greater-than sign in case you forgot :)
              if not params[0].endswith(">") and not params[0].endswith(":"):
                params[0] += '>'
                log("added &gt; to a definition...")
              if params[0].endswith(":") and not params[0].endswith(": "):
                formatNames.insert(0, params[0])
                try: formatDefs.insert(0, params[1].replace(" ", ""))
                except IndexError:
                  print(
                    averylib.AnsiCode('0;1;31') + f"Error on line {num+1}: No second argument in \"{params[0]}\"; did you miss a comma?" + averylib.ansi_code('0')
                  )
                  log("prevented a malformed definition! \
                      error message: \"" + f"Error on line {num+1}: No second argument in \"{params[0]}\"; did you miss a comma?\"")
                params[0] += " "
              formatNames.insert(0, params[0])
              # remove every space from the defs
              try: formatDefs.insert(0, params[1].replace(" ", "")); log("removing spaces from definition...")
              except IndexError:
                print(averylib.AnsiCode('0;1;31') + f"Error on line {num+1}: No second argument in \"{params[0]}\"; did you miss a comma?" + averylib.ansi_code('0'))
                log("prevented a malformed definition! \
                    error message: \"" + f"Error on line {num+1}: No second argument in \"{params[0]}\"; did you miss a comma?\"")
              # usingDefs = True
              continue
            after_first_line = True

            # check for custom format commands
            # HOLY FUCKING SHIT IT WORKS!!!!!!!!!!!!!!!!!!!!! YEAAAAAAAAAAAAAAAASSSSSSSSSSSSSSSSSSSSS!!!!!!!!!!!!!!!
            log("finding custom codes...")
            if formatNames != []:
              for num, name in enumerate(formatNames):
                if formatNames[num] in i:
                  i = i.replace(formatNames[num], formatDefs[num])

            # parse the line
            log("applying builtin codes...")
            if "CONT>" in i:
              continue_text = True
              i = i.replace('CONT>', '')

            if 'NOBR>' in i:
              nobr = True
              i = i.replace('NOBR>', '')

            if "CLRA>" in i and "CLRB>" in i:
              clear = "both"
              i = i.replace("CLRA>", "").replace("CLRB>", "")
              after_first_line = False

            if 'CLRA>' in i:
              clear = 'after'
              i = i.replace('CLRA>', '')

            if 'CLRB>' in i:
              clear = 'before'
              i = i.replace('CLRB>', '')
              after_first_line = False

            if "BR>" in i or "BREAK>" in i:
              i = i.replace("BR>", "\uda00")
              i = i.replace("BREAK>", "\uda00")

            # reset
            if 'RES>' in i:
                i = i.replace('RES>', '\ud7fc')
            if 'RESET>' in i:
                i = i.replace('RESET>', '\ud7fc')

            # background colors
            if "BGWHI>" in i:
              i = i.replace("BGWHI>", '\udb00')
            if "BGRED>" in i:
              i = i.replace("BGRED>", '\udb01')
            if 'BGBLU>' in i:
                i = i.replace('BGBLU>', '\udb02')
            if 'BGGRN>' in i:
                i = i.replace('BGGRN>', "\udb03")
            if 'BGYLW>' in i:
                i=i.replace('BGYLW>', '\udb04')
            if 'BGPNK>' in i:
                i = i.replace('BGPNK>', '\udb05')
            if 'BGCYN>' in i:
                i = i.replace('BGCYN>', '\udb06')
            if 'BGPUR>' in i:
                i = i.replace('BGPUR>', '\udb07')
            if 'BGLME>' in i:
                i = i.replace('BGLME>', '\udb08')
            if 'BGGRY>' in i:
                i = i.replace('BGGRY>', '\udb09')
            if "BGBLK>" in i:
              i = i.replace('BGBLK>', '\udb0a')
            if "BGORN>" in i:
              i = i.replace("BGORN>", "\udb0b")

            # light colors
            if 'LGRN>' in i:
                i = i.replace('LGRN>', '\ud807')
            if 'LGRY>' in i:
                i =i.replace('LGRY>', '\ud808')
            if 'LBLU>' in i:
                i = i.replace('LBLU>', '\ud809')

            # dark colors
            if 'DGRY>' in i:
                i =i.replace('DGRY>', '\ud80a')

            # colors
            if 'RED>' in i:
                i = i.replace('RED>', '\ud7fd')
            if 'BLU>' in i:
                i = i.replace('BLU>', '\ud7fe')
            if 'GRN>' in i:
                i = i.replace('GRN>', "\ud7ff")
            if 'YLW>' in i:
                i=i.replace('YLW>', '\ud800')
            if 'PNK>' in i:
                i = i.replace('PNK>', '\ud801')
            if 'CYN>' in i:
                i = i.replace('CYN>', '\ud802')
            if 'PUR>' in i:
                i = i.replace('PUR>', '\ud803')
            if 'WHI>' in i:
                i = i.replace('WHI>', '\ud804')
            if 'LME>' in i:
                i = i.replace('LME>', '\ud805')
            if 'GRY>' in i:
                i = i.replace('GRY>', '\ud806')
            if "BLK>" in i:
              i = i.replace('BLK>', '\ud80b')
            if "ORN>" in i:
              i = i.replace("ORN>", "\ud80c")



            # other text formatting
            # check for specified bold area
            if 'BLD(' in i:
              bold = i[i.find('BLD(') + 4 : i.find(')')]
              i = i.replace(f"BLD({bold})", f"\udff2{bold}\udff3")
            # bold the whole line
            elif 'BLD>' in i:
              i = i.replace('BOLD>', '\udff2')
              i = "" + i + '\udff3'

            # same as above
            if 'BOLD(' in i:
              bold = i[i.find('BOLD(') + 5 : i.find(')')]
              i = i.replace(f"BOLD({bold})", f"\udff2{bold}\udff3")
            elif 'BOLD>' in i:
              i = i.replace('BOLD>', '\udff2')
              i = "" + i + '\udff3'

            # check for specified italic area
            if 'ITAL(' in i:
              italics = i[i.find('ITAL(') + 5 : i.find(')')]
              i = i.replace(f"ITAL({italics})", f"\udff0{italics}\udff1")
            # italicize the whole line
            elif 'ITAL>' in i:
              i = i.replace('ITAL>', '\udff0')
              i = "" + i + '\udff1'

            # check for portrait
            if i.startswith('PORT('):
              portrait = i[i.find('PORT(') + 5 : i.find(')')]
              i = i.replace(f"PORT({portrait})", "", 1)
              i = i.removeprefix(' ')
            # or ansi code
            elif i.startswith("ANSI("):
              ansi = i[i.find('ANSI(') + 5 : i.find(')')]
              i = i.replace(f"ANSI({ansi})", f"\udc00{ansi}\udc01")
            # or speed
            elif i.startswith('SPD('):
              try:
                textSpeed = float(i[i.find('SPD(') + 4 : i.find(')')])
              except ValueError:
                print(averylib.AnsiCode("0;1;31") + f"error: Speed \"{i[i.find('SPD(') + 4 : i.find(')')]}\" is not a valid number!" + averylib.AnsiCode("0"));
                log("invalid number in SPD()! \
                  error message: \"" + f"error: Speed \"{i[i.find('SPD(') + 4 : i.find(')')]}\" is not a valid number!\"")
                continue
              i = i.replace(f"SPD({textSpeed})", "", 1)
              i = i.replace(f"SPD({int(textSpeed)})", "", 1)
            # or nameplate
            elif i.startswith("NMPLT("):
              nameplate = i[i.find('NMPLT(') + 6 : i.find(')')]
              i = i.replace(f"NMPLT({nameplate})", '', 1)
              i = i.removeprefix(' ')
              if averylib.readline("options.txt", 6) == "0":
                nameplate = "<\\none/>"
            # or indent
            elif i.startswith("INDNT("):
              try:
                text_indent = int(i[i.find('INDNT(') + 6 : i.find(')')])
              except ValueError:
                print(averylib.AnsiCode("0;1;31") + f"error: Indent \"{i[i.find('INDNT(') + 6 : i.find(')')]}\" is not a valid number!" + averylib.AnsiCode("0"));
                log("invalid number in INDNT()! \
                  error message: \"" + f"error: Indent \"{i[i.find('INDNT(') + 6 : i.find(')')]}\" is not a valid number!\"")
                continue
              i = i.replace(f"INDNT({text_indent})", '', 1)

            # check all of that stuff again
            if 'SPD(' in i:
              try:
                textSpeed = float(i[i.find('SPD(') + 4 : i.find(')')])
              except ValueError:
                print(averylib.AnsiCode("0;1;31") + f"error: Speed \"{i[i.find('SPD(') + 4 : i.find(')')]}\" is not a valid number!" + averylib.AnsiCode("0"));
                log("invalid number in SPD()! \
                  error message: \"" + f"error: Speed \"{i[i.find('SPD(') + 4 : i.find(')')]}\" is not a valid number!\"")
                continue
              i = i.replace(f"SPD({textSpeed})", '', 1)
              i = i.replace(f"SPD({int(textSpeed)})", "", 1)

            if i.startswith("ANSI("):
              ansi = i[i.find('ANSI(') + 5 : i.find(')')]
              i = i.replace(f"ANSI({ansi})", f"\udc00{ansi}\udc01")

            if 'PORT(' in i:
              portrait = i[i.find('PORT(') + 5 : i.find(')')]
              i = i.replace(f"PORT({portrait})", '', 1)
              i = i.removeprefix(' ')

            if 'NMPLT(' in i:
              nameplate = i[i.find('NMPLT(') + 6 : i.find(')')]
              i = i.replace(f"NMPLT({nameplate})", '', 1)
              i = i.removeprefix(' ')
              if averylib.readline("options.txt", 6) == "0":
                nameplate = "<\\none/>"

            if 'INDNT(' in i:
              try:
                text_indent = int(i[i.find('INDNT(') + 6 : i.find(')')])
              except ValueError:
                print(averylib.AnsiCode("0;1;31") + f"error: Indent \"{i[i.find('INDNT(') + 6 : i.find(')')]}\" is not a valid number!" + averylib.AnsiCode("0"));
                log("invalid number in INDNT()! \
                  error message: \"" + f"error: Indent \"{i[i.find('INDNT(') + 6 : i.find(')')]}\" is not a valid number!\"")
                continue
              i = i.replace(f"INDNT({text_indent})", '', 1)

            if 'BLD(' in i:
              bold = i[i.find('BLD(') + 4 : i.find(')')]
              i = i.replace(f"BLD({bold})", f"\udff2{bold}\udff3")
            elif 'BLD>' in i:
              i = i.replace('BOLD>', '')
              i = "\udff2" + i + '\udff3'
            if 'BOLD(' in i:
              bold = i[i.find('BOLD(') + 5 : i.find(')')]
              i = i.replace(f"BOLD({bold})", f"\udff2{bold}\udff3")
            elif 'BOLD>' in i:
              i = i.replace('BOLD>', '')
              i = "\udff2" + i + '\udff3'

            while 'BLD(' in i:
              bold = i[i.find('BLD(') + 4 : i.find(')')]
              i = i.replace(f"BLD({bold})", f"\udff2{bold}\udff3")
            while 'BOLD(' in i:
              bold = i[i.find('BOLD(') + 5 : i.find(')')]
              i = i.replace(f"BOLD({bold})", f"\udff2{bold}\udff3")

            if 'ITAL(' in i:
              italics = i[i.find('ITAL(') + 5 : i.find(')')]
              i = i.replace(f"ITAL({italics})", f"\udff0{italics}\udff1")
            elif 'ITAL>' in i:
              i = i.replace('ITAL>', '')
              i = "\udff0" + i + '\udff1'

            while 'ITAL(' in i:
              italics = i[i.find('ITAL(') + 5 : i.find(')')]
              i = i.replace(f"ITAL({italics})", f"\udff0{italics}\udff1")

          i = i.replace('ESC>', '', 1)

          # pass everything to text display
          if i.strip() != "" or i.strip() == "" and not skipWhitespace:
            if i == "\uda00":
              print('\n')
            if i == "":
              print()
            else:
              GetLineIndent(text_indent); text.display(i, textSpeed, continue_text, clear, portrait, nameplate, nameplateStart, nameplateEnd, nobr, skipWhitespace, text_indent)

            print(averylib.AnsiCode("0"), end='')

      # let the user know the script is done
      if nobr:
        print()
      logging.log("ending script...")
      GetLineIndent(text_indent); endInput = input("End >")
      averylib.clear()
      # secret option to replay the story
      if endInput == "replay":
        try: logging.log("restarting story..."); Taimen(file, path)
        except: logging.Error();
        return
      logging.log("exiting taimen!")
      return

    # if the user ctrl+c's, don't crash
    except KeyboardInterrupt: pass

  except: logging.Error();