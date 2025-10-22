#!/usr/bin/env -S python3 -Wall


# A FAIRE
#   * S'assurer que tous les 'pip install .*" soit visisbles au premier lancement.
#

#VERSION:   20251021
#   * Ajouter procédure pour sucker docker-compose.yml
#VERSION:   20251002:   
#   NCC03b
#       Extraire: Option pour Option.py 


import sys
sys.setrecursionlimit(319)

from typing import Dict, List, Any, Optional, Union


import traceback


#INSERT Option.py START

"""
VERSION: 2029102

(c) GLP3
José Mans
1999-2025
"""

# VERSION 20251001:
#   * Add gestion tuple() dans >= 2
#


# Licence Option.{pm,py,sh,php} : GPLv3
class Option:
    """
    """
    def __init__(self):
        self.stderr     = []

    # Formate selon le modtif array[0] avec options array[1:]
    # Gère une sorte de Data::Dumper quand array[1/] contient un objet...
    def valist(self, *array):
        ret     = ""

#        print("ARRAY(%d)\n" % len(array))
#        print("  type_array='%s'\n" % type(array))
#        for n, line in enumerate(array):
#            print("    '%d(%s)' => '%s' (%s)\n" % (n, type(n), line, type(line)))
        if len(array) >= 2:
            elements    = array[1:]
#            elements    = []
#            #
#            if 0:
#                # Convertion object in str/tuple
#                for element in array[1:]:
#                    if isinstance(element, object):
#                        #json_format = json.dumps([obj.dump() for obj in element], indent=2, ensure_ascii=False)
#                        elements.append(repr(element))
#                    else:
#                        elements.append(element)
#                elements    = tuple(elements)
#                elements    = elements
#
#            if 1:
#                for element in array[1:]:
#                    elements.append(element)
#                elements    = tuple(elements)
#                print("len elements: %d" % (len(elements)) )
#                print(" array[0]: %s" % (array[0]) )
            try:
                #arg     = (array[0] % (array[1:]) )
                arg     = (array[0] % (elements) )
            except (TypeError) as e:
                # pas assez de %...
                raise(e)
            ret     = arg
        else:  # forme () et (99)...
            if type(array[0]).__name__ != "NoneType":
                ret     = array[0]
        return ret


#INSERT Option.py END





#INSERT jm_debug20251003.py START
#!/usr/bin/env -S python3 -Wall


# Tuto : https://docs.python.org/fr/3.5/tutorial/controlflow.html#default-argument-values

# MANQUE / jm_debug.py
#       &pop() Vérification à effectuer pour éviter : out of range !

# Argv Parser - Version Python3
# Converti depuis jm_debug.pm (Perl)

# Licence jm_debug : https://mans.gyptis.org/w/Mail2shell_licence
# INITAL: 1999

# A FAIRE
#
#   Coté jm_debug.pm
#       &trace() dans &verbose, ajouter notion trace=+oo pour couper les X dernier caractères.
#
#
# VERSIONS:
# 20251006: * &verbose() ajout coupage du tracing avec trace > 1
#             + Désactivation de elements
#
# 20251004: * &verbose() bloque quand pas de str, alors str(message)
# 20251001
# 20250929
# 20250629: Version jumelle de  jm_debug.jm Version:
# 20250623: Ajout de &log() AND redirection vers verbose si self.logfile = True
# 20250619: Suppression sommaire dans test()...
# 20231014: Version originelle, convertire de jm_debug même date.

# Pour info
#       __all__ = ['jm_debug', 'MaClasse']  # Exporte uniquement ces 2 classes si : from jm_debug import *




import sys
import os
import urllib.parse
import traceback
import inspect
from typing     import Dict, List, Any, Optional, Union
from datetime   import datetime
from time       import gmtime, strftime

import pprint



"""

    ATTENTION: version importée de NCC03b !

"""

class jm_debug:
    """Classe de base pour le debug - équivalent de jm_debug.pm"""
    
    options_default_jm = {
                            "level":    1,
                            "trace":    0,
                            "prefix":   "",
                            "endline":  os.linesep, # equiv $/
                            "log_file": "",
                            "timestamp":    0,

                            "indent":   4,
                        }
    #
    #   opt         options users
    #   self.opt    Object option
    #   options_default
    #               Class option
    def __init__(self,
                 opt: Dict[str, str] = {}, # Method from jm_debug.pm origin
                 #args: Optional[List[str]] = None,
                 #level: int = 0,
                 #log_file: Optional[str] = None,
                 #prefix: str = "",
                 #trace: Optional[int] = 0
                 ):

        self.options_default = jm_debug.options_default_jm

        # verif si opt existe et si {} : inherit
        if not "opt" in vars(self):
            self.opt    = {}
        elif not isinstance(self.opt, dict):
            raise ValueError ("self.opt is not of type Dict")

        if len(opt) > 0:
            jm_debug.init(self, options_default=jm_debug.options_default_jm, opt=opt)

    def init(self,
             opt,
             options_default: Optional[Dict] = {},
             types: Optional[str] = ""
             ):

        # si types="", on veut les valeurs par défault de jm et non celle de l'appelle de &init( ... options_default
        if types != "":
            options_default = jm_debug.options_default_jm

        # Vérification depuis : self.opt, options_default et opt.
        # Si définie dans self.opt alors c'est que lié à l'héritage ou
        # une définition d'une autre instance kkpart....
            # Checking from: self.opt, options_default, and opt.
            # If defined in self.opt, then it's either inherited or
            # a definition of another instance somewhere....

        # Seules les options_default présentes dans "opt" sont stockées dans self.opt
        for key, value in options_default.items():
            if not key in opt:
                if not key in self.opt:
                    # Définie nulle part, donc value default !
                    self.opt[ key ] = value
            else:
                try:
                    #self.opt[ key ] = type(value)(opt[ key ]) # level =[] Typerror!   /  INFO0251007
                    #self.opt[ key ] = type(value)(self.self_opt(key)) #jm_debug.model_opt( key ))
                    #20251010:self.opt[ key ] = type(value)(opt[key])
                    self.opt[ key ] = opt[key]
                except TypeError as e:
                    raise TypeError(f"The value type of opt[\"{key}\"] is not of type '{type(value).__name__}' but of type '{type(opt[key]).__name__}'")

    def __getattr__(self, name):#, **kwargs):
        """
        """
        ret     = None

        def lll(*args, **kwargs):
            self.verbose(256, "  type( args ) '%s', contenu: '%s'\n" % (type(args), args))
            self.verbose(256, "  type( kwargs ) '%s', contenu: '%s'\n" % (type(kwargs), kwargs))
            return self.model_opt(name, *args)

        #if hasattr(self, "opt"):    # Tjs vérifier si ca existe dans self (depuis __getattr__), sinon boucle!
        if "opt" in vars(self):    # Tjs vérifier si ca existe dans self (depuis __getattr__), sinon boucle!
            if name in self.opt:    # on pourrait mettre self.options_default, mais en cas de héritage ca n'aurait plus de sens !
                return lll
        else:
            raise AttributeError(f"'{self.__class__.__name__}' Method or Variable '{name}' unknown")
        return ret

    def verbose(self, level: int, message: str, *args) -> None:
        """Affiche un message de debug si le niveau est suffisant"""
        if self.level() >= level:
            buf         = self.prefix()
            timestamp   = ""

            if self.timestamp() > 0:
                # formatage temps
                #(sec, min, hour, day, mon, yeah)    = datetime.now()
                timestamp    = datetime.now()
                buf     = buf + time.strftime("(%Y%m%d %H:%M:%S): ")

            if self.trace() > 0:
                stack   = inspect.stack()
                frame   = stack[1]
                #print(f"_-_-_-_-> {frame.filename}/{frame.function}({frame.lineno})")
                caller  = (f"{frame.function}({frame.lineno})")
                if self.trace() > 1:
                    end     = len(buf)
                    start   = end - self.trace()
                    buf     = (buf + ("%20s(%4d): " % ( frame.function, frame.lineno )))[start:end]
                else:
                    buf     = buf + ("%20s(%4d): " % ( frame.function, frame.lineno ))
            #formatted_message = (buf + message) % args if args else message # peut-être remplacé par valist comme dans jm_debug.pm
            #output  = formatted_message
            #print(output, end=self.opt["endline"], file=sys.stderr)

            #buf     = Option.valist(self, buf + str(message), *args)
            buf     = Option.valist(self, buf + message, *args)
            buf     += self.endline()


            #print(buf, end=self.endline(), file=sys.stderr)
            print(buf, end="")

    def log(self, string="", value: Optional[str] = "" ):
        ret     = False
        file    = self.opt.get("log_file")

        if file != "":

            # formatage temps
            #(sec, min, hour, day, mon, yeah)    = datetime.now()
            time    = datetime.now()
            time    = time.strftime("(%Y%m%d %H:%M:%S): ")
            try:
                out     = open( self.log_file(), "w")
                out.write(time + string + self.opt["endline"] )
                out.close()
                ret     = True
            except (FileNotFoundError) as e:
                self.verbose(1, "!!: Error open write file, log_file='%s', error system: %s" % (self.log_file(), e) )
            except (PermissionError) as e:
                self.verbose(1, "!!: Error open write file, log_file='%s', error system: %s" % (self.log_file(), e) )

        else:
            self.verbose(1, "Log(): file name is not defined, log_file='%s'" % (self.log_file()) )

        return ret

    def level(self, level: Optional[int] = None) -> int:
        """Getter/Setter pour le niveau de debug"""
        return self.model_opt("level", level)
    
    def log_file(self, *log_file ) -> str:
        """Getter/Setter pour la destination /path/file"""
        return self.model_opt("log_file", *log_file)
    
    def prefix(self, *prefix) -> str:
    #NOK:def prefix(self, prefix: Optional[int] = None, *value ) -> str:
    #def prefix(self, prefix: Optional[int] = None, value: Optional[str] = "" ) -> str:
        """Getter/Setter pour le prefix='begin...'"""
        return self.model_opt("prefix", *prefix)
    
    def endline(self, *endline ) -> str:
        """Getter/Setter pour le iendline='END OF LINE:" """
        return self.model_opt("endline", *endline)
    
    def trace(self, trace: Optional[int] = None) -> int:
        """ Mode trace appelant """
        return self.model_opt("trace", trace)
    
    def timestamp(self, timestamp: Optional[int] = None) -> str:
        """Getter/Setter pour le niveau de debug"""
        return self.model_opt("timestamp", timestamp)
    
    def raz(self):
        self.opt    = {}
        self.init( opt=jm_debug.options_default_jm )

    def push(self, *array) -> None:
        """
    Empiler les options de &prefix(), &endline(), ...

        Syntaxe
                &push([ prefix | endline ], format, ... )

            push('prefix', 'nouveau préfix');
                Empile 'nouveau préfix' dans la table de prefix


            push('prefix', 'prefix(%s)', $var)
                           ^^^^^^^^^^^^^^^^^^ (A)
                Empile (A) en utilisant de options au format sprintf / printf / ( %s % var )
            
            push('prefix')
                Renvoie la liste de tous les préfix sous forme de table[]
                my @table = elf.opt[ name ] : Perl {$obj->push('prefix')};
                 ou
                \\my @table = $obj->push('prefix'); # Perl v5.22
    
    EXEMPLE simple qui concerne obj->prefix()
        Empile 'nouveau préfix' dans les options de la méthode $obj->prefix().
        l'appelle = $obj->prefix() renvoie donc la dernière chaine ajoutée.

        pop('prefix') supprimer le dernier prefix ajouté.

        <!> $obj->prefix() renvoie '' s'il ne reste plus rien dans la file...
    format
        see man 3 printf or  https://docs.python.org/3/library/stdtypes.html#printf-style-string-formatting
        """
        name        = array[0]
        ret         = []
        buf         = Option.valist(self, *array[1:])
        table       = []

        if name in self.opt:
            if type(self.opt[ name ]).__name__ != "list":
                table.append( self.opt[ name ] )    # Forme scalaire / str()
                self.opt[ name ]    = [ self.opt[ name ] ]
#            else:
#                table           = self.opt[ name ]    # placé pour garder le style de jm_debug.pm mais initule en py!
            pass
        else:
            # Ici on accepte d'ajouter kkch qui n'est pas prévu par self.options_default.* dans self.opt
            self.opt[ name ]    = []

        if len(array) > 1:
            #table.append( buf )
            #self.opt[ name ]    = table
            ret     = self.opt[ name ].append(buf)
        else:
            ret     = self.opt[ name ]    # en Perl ca retourne self.opt[ name ]...
        return ret

    def pop(self, name: str = "", *array) -> str:
        """
        RETURN the element removed from the list
                or the one present if it is unique
                or "" if list empty.
            pop(name): self.opt[ name ] = "last" | ['last'] RETURN 'last' and empty to self.opt[ name ], either self.opt[ name ] = []
            pop(name): self.opt[ name ] = "first" | ['first', 'last'] RETURN 'last' and self.opt[ name ] becomes ['first']
        """
        #name        = array[0]
        ret         = ""
        table       = []
        try:
            if name in self.opt:
                if type(self.opt[ name ]).__name__ != "list":
                    ret                 = self.opt[ name ]  # Forme scalaire / str()
                    self.opt[ name ]    = ""
                elif len( self.opt[ name ] ) > 0:
                    ret     = self.opt[ name ].pop()
        except (IndexError) as e:
            ret = ""
        return ret

    def model_opt(self,
                  *array
                  ):
        """
            <!> peut faire office de Get, surtout sur une structure [] et non :ascii: ou :digit:
        """
        #CTOK: print("Méthodes tuple:", [m for m in dir(array) if not m.startswith('_')])
        #CTOK: print("Méthodes List:", [m for m in dir(List) if not m.startswith('_')])
#        for n, ke in enumerate(array):
#            print("  opt N°%d, => '%s', type='%s'\n" % (n, ke, type(ke).__name__) )
        name    = array[0]
        argv    = array[1:]
        arg     = ""

        if len(argv) >= 2:  # equiv :  elsif ($#_ == 0 )
            # pour le format self.prefix(name, format, optN, ...)
            arg                 = Option.valist(self, *argv ) #(argv[0] % (argv[1:]) )
            self.opt[ name ]    = arg
        elif len(argv) == 1:   # forme (99) et (name, 99)...
            if type(argv[0]).__name__ != "NoneType":
                self.opt[ name ]= argv[0]
            #arg                 = self.opt[ name ]
            arg = self.self_opt(name)
        else: # type(array).__name__ == "int": # equiv :  else Perl
            # On vérifie que 'name' existe, sinon except! vive Perl !
            if name in self.opt:
                # Demande de renvoie de la valeur self.opt[ name ]
                # Donc pas de <class list> pour le moment.

#                refaire ici pour coincidé avec return_default()
#                virer self.opt[ name ]).__name__et remlplacer par autre chose
#
#                refiare func get pour jm_ voire argv en vrifiant sir dans opt, self.opt et sinon prendre valeur default.
#                voir de rendre options_default dispo, si def?!:
                if type(self.opt[ name ]).__name__ == "list":
                    if len(self.opt[ name ]) > 0: # s'il y a rien, on ne peut pas renvoyer un tableau
                        arg         = self.opt[ name ][len(self.opt[ name ]) - 1]
                    else:
                        # Il s'agit d'un tableau vide, donc on laisse arg="" être retournée...
                        pass
                else:
                        arg         = self.opt[ name ]  # ancien format : str, int, ...
                        arg         = self.self_opt( name )  # ancien format : str, int, ...
            else:
                # 'name' n'existant pas, on détermine le type de valeur à retourner au cas où d'un cast comme dans &init INFO0251007
                arg = self.return_default(name)
        return arg

    # On ne gère que str(), int() et list()
    # On cherche à savoir quoi renvoyer, via options_default.*
    def self_opt(self, name):
        if name in self.opt:
            if type(self.opt[ name ]).__name__ == "list":
                if len(self.opt[ name ]) > 0: # s'il y a rien, on ne peut pas renvoyer un tableau
                    arg         = self.opt[ name ][len(self.opt[ name ]) - 1]
            else:
                arg = self.opt[ name ]
        else:
            arg = self.return_default(name)

        return arg

    def return_default(self, name):
        # 'name' n'existant pas, on détermine le type de valeur à retourner au cas où d'un cast comme dans &init INFO0251007
        arg = None
        if name in self.options_default:
            arg = self.options_default[ name ]
        else:
            raise TypeError("FATAL ERROR: '%s' does not exist in 'self.options.default'. Unable to send the correct type and default value" % (name) )
            print("       : %s" % (self.options_default) )
        return arg

    def test( *args ):

        opt     = {
                # For jm_debug&
                    "level":        1,
                    "prefix":       "=> ",
                    #"log_file":     "/tmp/test.txt",
                }

        if len(args) == 0:
            log = jm_debug( opt )
        elif type(args[0]).__name__ == "jm_debug":
            self    = args[0]
            log     = self
        else:
            raise("Unknown behavior in jm_debug.test()!")

        # AUTO TEST  START
        Test        = jm_debug( opt )
        Time        = datetime.now()
        autotest    = Time.strftime("(%Y%m%d %H:%M:%S): ")

        level   = Test.level()
        if (level != 1):
            Test.verbose(1, "&level() ne renvoie pas 1")
        if (type(level).__name__ != "int"):
            Test.verbose(1, "&level() n'est pas du bon type, actuel='%s', attendu='%s'", type(level).__name__, type(Test.options_default_jm["level"]).__name__)

        def PreFix(arg):
            if (Test.prefix() != arg):
                Test.verbose(1, "&level() ne renvoie pas la valeur par défaut du constructeur jm_debug(opt), valeur attentu '%s', retournée '%s'", (arg, Test.prefix()) )
            else:
                Test.verbose(0, "Test prefix('=> ') : success")
        PreFix("=> ")

        Test.push("prefix", autotest)
        if type(Test.opt["prefix"]).__name__ != "list":
            raise ValueError ("""
jm_debug.prefix devrait être une 'list' et ce n'est pas le cas, c'est de type '%s'
        jm_debug.opt['prefix'] vaut '%s'
""" % (type(Test.opt["prefix"]).__name__, Test.opt["prefix"]))
        else:
            Test.verbose(0, "Test push / prefix : success")
        if (Test.prefix() != autotest):
            Test.verbose(1, "&push / &preifx ne renvoie pas 1")

        # endline
        def EndLine( arg ):
            if Test.endline() != arg:
                raise ValueError ("jm_debug.endline() renvoie mauvaise valeur '%s'  ==>  attendu '%s'" %  ( pprint.pformat(Test.endline()),  pprint.pformat(os.linesep)) )
            else:
                Test.verbose(0, "Test endline( jm_debug.opt.endline... ) : success")

        EndLine( os.linesep )
        endline     = "_(EndLine)_" + os.linesep
        Test.push("endline", endline)
        EndLine( endline )

        # Push boucle
        push    = Time.timestamp()
        for n in range(99):
            new = str(push) + (":%-2d " % (n))
            Test.push("prefix", new )
            PreFix(new)
        # AUTO TEST  END
        exit(0)

        print("* Actual lvl debug is '%d'\n" % log.level())
        print("* New lvl debug is '%d'\n" % log.level( 10 ))
        log.verbose(30, "Si vous voyez ce message, supprimez-moi :) ")

        print("\n* NEW prefix debug, actual='%s' define on instance\n" % log.prefix())
        print("*  change prefix debug by '====>' in options\n")
        log.prefix('====>')
        log.verbose(10, "with new prefix !")

        print("\n* Message in log_file='%s'\n" % log.log_file())
        log.prefix('jm_debug.pm:')
        if log.log("Message logged from module '%s'" % (log.__class__.__name__) ):
            log.verbose(10, "   see file '%s'" % log.log_file())

        print("\n* Prefix numbered sample with log->prefix(\"-%%03d> \"); and nb=1 :\n")
        nb  = 1
        log.prefix("-%03d> ")
        log.verbose(10, "Log enregistrée numérotée avec &verbose()", nb)
        nb  += 1
        log.verbose(10, "Log enregistrée numérotée avec &verbose() et nb++", nb)
        nb  += 1
        log.verbose(10, "Log enregistrée numérotée avec &verbose(), nb++ avec option supplémentaire opt='%s'", nb, "Option sup!")

        print("\n* Push/Pop : push('prefix', 'prefix_P[ush-op];'), pop('prefix')\n")
        log.prefix("First")
        log.push("prefix", "prefix_P[ush-op]; ")
        log.verbose(10, "  <- new prefix defined by push()")
        log.verbose(10, "  List of prefix : %s", log.opt['prefix'])
        log.pop('prefix')
        log.verbose(10, "  pop('prefix'), List of prefix : %s", log.opt['prefix'])
        exit(0)


#if __name__ == "__name__":
if "jm_debug" in sys.argv[0]:
    jm_debug.test()

#INSERT jm_debug20251003.py END





#INSERT Argvv1.py START
#!/usr/bin/env -S python3 -Wall

#import inspect
import os
import pprint
import sys
#import traceback
#import urllib.parse
from typing import Dict, List, Any, Optional, Union

#from datetime import datetime

try:
    from Couleurs import Couleurs
except ImportError:
    #print("erreur")
    #exit(0)
    pass

#from jm_debug20250929 import jm_debug

# A FAIRE:
#   
#   push("level", x) en cours
#       car renvoie [....] et non l'entier. Utilisation de model_opt(...) pour compenser
#       ce qui entraine une restructuration du bas nivo de jm_ et probablement Argv.
#
#   * get_list / Dump voivent-ils envoyé list mais aussi self.opt ?
#
#   *   A __getattr__ réfléchir à usage de obj.INCONNU qui serait équiv. obj.Get("INCONNU") / obj.INCONNU = val
#
#   Coté jm_debug.pm Argv.pm
#       placer :
#           options_default_jm
#           options_default_argv
#               "indent" => 4,
#           refaire init pour argv=disable
#               celui de self.opt    pour désactiver @ARGV
#               celui de self.opt.list  pour tout désactiver.
#           +   refaire set, get pour raccorder à Argv.py
#           Add Del(..., ...)
#   * Ajouter mode debug pour exit() si erreur, qu'on puisse choisir si continuer ou arrêter
#     en cas d'errreur comme dans Analyse() ignorée parce que method() n'est pas le bon.
#     debug déclancherait l'arrêt si == True
#     Là où il faut arrêter aurait un self.debug(0, "..." à la place d'un verbose().
#     La fonction &debug lancerait verbose et si "debug=true" lance un raise()
#
#PRE-VERSION20251008:
#   * Ajout jm_debug.options_default, quand self.opt={} les arg = self.opt["name"] plantent!
#     Par certain que ce soit idéale.
#   * AUTOTEST dans test() afin de vérifier si traitement atteint object.
#
# VERSION20251003:   
#   * Ajout de &Del(..., ..., default="")
#   * &init(), Set(), get, exists prennent le nouveau format Dict[str, {value: val}]
#     Ceci afin de préserver la référence des valeurs de options_default.*
#       soit self.list[key]["value"]    = value
#     Ce n'est pas le bon choix, mais manque de temps...
#     - il existe une énième list : self.lliist2 mais j'ai honte de m'en servir :)
#   * Add &Get_list() qui renvoie une liste au format Dict[str, any] au lieu de la nouvelle Dict[str, {value: val}]
#
# VERSION20251002:   
#   * Argv.init, ajout d'1 2e if pour vérifier si list ou argv sont présent dans opt et opt[list]
#     pas vérifier si ok
#   * Argv.Display() transaction = Argv( opt=self.argv.opt ) Est déplacé à l'interrieur du for, car sinon transaction n'est jamais changé.
#
# VERSION20250629: Version complette de jm_debug.jm
# VERSION20250626: Initiale
#   A FAIRE
#
#   NCC03b
#       Extraire: Option pour Option.py 

"""
Mini Guide (light)


Argv Parser - Version Python3
Converti depuis Argv.pm / jm_debug.pm / Option.pm (Perl)
VERSION: 20250629: Version complette de jm_debug.jm
VERSION: 20250626: Initiale


Argv permet de fusionner les arguements passés à la console avec ceux
contenus dans une liste au format Dict dans l'instance pyton.

Evite de développer le code source pour rendre cohérent les
options de console avec le code python.

Les arguements de la console remplacent ceux du code source. Ormis si
l'option argv=disable dans le code source, ce qui annule l'effet.


Prend les arguments fournit par la console, ceux du construction d'objet
et les classes héritées pour les fusionners et utiliser sous forme d'option
obj.Get / Set

    argv    = Argv( opt=Dict )
    argv.Get(name)
    argv.Set(name, value)
    argv.Exists("get")
        return False or True
    argv.Del("name", ..., default="")
    argv.Dump() equiv. argv.list !
    argv.Copy()
        Duplicate the class instance
    argv.replace_in_opt( List_ref, List_To_Copy)


    argv    = Argv()
    argv.method("unix" | "http")
    Argv.init()
    argv.Analyse( Dict )

Exemple d'utilisation:
    ./script.py port=80 file=/tmp/log.txt level=0 present
    
    ou en code:
    
    argv = Argv(method="unix", level=99, args=sys.argv[1:])
    print(f"Port: {argv.Get('port')}")
    print(f"File: {argv.Get('file')}")

<!> voir Argv.test()

"""

# Licence Argv.{pm,py,sh,php} : GPLv3
# Création: 2001-2025
# VERSION: 2025 03 01
# VERSION: 2023 08 11
# INITIAL:  2001
#for DEV class Argv(jm_debug, Couleurs):
class Argv(jm_debug):
    """
    Analyseur d'arguments de ligne de commande
    Équivalent du module Perl Argv.pm
    """
    
    VERSION = "1.0.40"
    
    options_default_argv = {
                            "level":    1,
                            "method":   "unix",
                            "argv":     "",
                            "list":     [],

                            "indent":   4,
                        }


    def __init__(self,
                 opt: Optional[Dict[str, str]] = {},
                 **kwargs
                 ):
        """
        Initialise l'analyseur d'arguments
        
        Args:
            Propre à Argv
                method: "unix" pour ligne de commande, "http" pour paramètres web
                list: liste d'arguments à analyser
            Hérité de jm_debug
                level: niveau de debug (0-99)
                log_file: fichier de log pour les messages de debug
                prefix: préfixe pour les messages de debug
                **kwargs: autres options
        """

        # verif si opt existe et si {}  :inherit
        if not "opt" in vars(self): #inherited
            self.opt    = {}
        elif not isinstance(self.opt, dict):
            raise ValueError ("self.opt n'est pas de type Dict")

        super().__init__(opt=opt)
        
        self.options_default    = Argv.options_default_argv

        # attribution des valeurs par défaut à .opt pour Argv
        jm_debug.init(self, opt=opt, options_default=self.options_default) # ICI1

        self.list: Dict[str, any] = {}      # contient les arguments disponible avec &get/&set et analisés par &Analyse()
        self.argv: Dict[str, any] = {}      # contient les arguments passés par new() ou Analyse()
        # expérimental
        self.list_array: List[str] = []     # Non utilisé, prévu pour gérer l'ordre d'arrivé...
        self.lliist2: Dict[str, any] = {}     # contient les arguments disponible avec &get/&set et analisés par &Analyse()
        self.dcy    = None
        
        if opt:
            Argv.init(self, opt=opt)
        else:
            # On re init jm_debug malgré le super().__init__, car si opt n'existe
            # pas ou vide, jm_debug n'est pas initialisé et impossible
            # d'utiliser toutes ses méthodes.
                # We re-init jm_debug despite super().__init__, because if opt
                # doesn't exist, jm_debug isn't initialized and it's impossible
                # to use all its methods.
            jm_debug.init(self, options_default=self.options_default_jm, opt=opt)

        # <!> A partir d'ici on peut utiliser jm_debug.verbose et toute la clique!

    def init(self,
             opt,
             options_default: Optional[Dict] = {},
             types: Optional[str] = ""
             ):

        # on veut les valeurs par défault de Argv et non options_default
        if types != "":
            options_default = Argv.options_default_argv # pas encore utile, mais juste pour rappelle

        # Détermine 'method' principalement pour le contenu de &new(), car il
        # est conscidéré que le développeur doit savoir si c'est 'http' ou 'unix'
        # Précision faite pour method= depuis sys.argv[1:] qui ne sera donc pas
        # utilisée pour l'Analyse() ci-dessous.
        if "method" in opt:
            self.method(opt["method"])
        else:
            self.method("unix")
        
        # argv -> pour savoir si on fusionne sys.argv[1:] dans  opt["list"]
        argv_new    = True
        argv_shell  = True
        argv        = Argv()
        # If opt is empty, sys.argv[1:] default
		# Vérification de l'existance de opt["list"] et de ( opt["list"][argv] OR self.opt.list["argv"])
		#	* opt["list"] pour fusioner ces variable à self.opt.list
		#	* 'argv' afin de savoir s'il faut désactiver la fusion.
		#		self.opt["argv"] == "disable" est prioritaire sur opt["list"][argv]
		#		Donc si 'disable' et que opt["list"][argv]="" (enable) => pas de fusion
        def get_argv(*kwargs):
            ret = True
            for list in kwargs:
                #print("init: %s" (pprint.pformat(list, depth=99)) )
                #print("init type: %s" (type(list)) )
                if "argv" in list:
                    if list["argv"] in ["disable", "no", "false"]:
                        ret = False
                if "list" in list:
                    if "argv" in list["list"] in ["disable", "no", "false"]:
                        ret = False
            return ret

        if "list" in opt or "argv" in (self.opt or opt):
            #argv_new    = get_argv(self.opt, opt, opt['list']) # self.opt pour func inherit
            argv_new    = get_argv(self.opt, opt) # self.opt pour func inherit
            if "list" in opt:
                self.Analyse( opt["list"] ) # Ajoute tout dans self.list

            if argv_new:
                # Pour gérer argv=disable de sys.argv[1:] :
                #jm_debug.init(argv, options_default=argv.options_default_jm, opt=opt)
                argv.method("unix")
                argv.Analyse( sys.argv[1:] )
                if argv.Exists("argv"):
                    if argv.Get("argv").lower() in ["disable", "no", "false"]:
                        argv_shell  = False
                self.argv = ["argv=disable"]
        if argv_new and argv_shell:
            # on fusionne du new( opt=list ) et sys.argv[1:]
            # pour self.list (A)

            self.replace_in_opt( self.list, argv.list )
            # Ré init pour les Class dérivées.

            # (A) Mais aussi placer le résultat de argv.list dans self.opt.
            # Uniquement celles permisent par options_default_[jm|argv] !

            super().init( opt=Argv.Get_list(self), types=options_default )

            # attribution des valeurs par défaut à .opt pour Argv
            jm_debug.init(self, options_default=Argv.options_default_argv, opt=argv.Get_list())

        self.argv = sys.argv[1:]

    @classmethod
    def Copy(cls, argv):
        tmp = Argv(method=cls.method, level=argv.level())
        tmp.list        = argv.list.copy()
        tmp.lliist2     = argv.lliist2.copy()
        tmp.list_array  = argv.list_array.copy()
        tmp.argv        = argv.argv.copy()
        tmp.opt         = argv.opt.copy()
        return tmp

    def method(self, new_method: Optional[str] = None) -> str:

        """Getter/Setter pour la méthode d'analyse"""
        ret = ""
        if new_method is not None:
            ret = self.opt["method"]   = new_method
        elif "method" in self.opt:
            ret = self.opt["method"]
        return ret
    
    def Analyse(self, args: Union[List[str], Dict[str, any]]) -> 'Argv':
        """
        Lance l'analyse des arguments
        
        Args:
            args: Liste d'arguments (pour unix) ou dictionnaire (pour http)
            
        Returns:
            Self pour chaînage
        """
        #self.argv = args
        #self.list = {}
        #self.lliist2 = {}   # experimental
        #self.list_array = []    # experimental
        
        self.verbose(128, f"Méthode sélectionnée : '{self.method()}'")
        
        if args:
            if self.method() == "unix":
                if isinstance(args, list):
                    self._analyse_unix(args)
                else:
                    self.verbose(128, f"ERR: Liste {type(list())} attendue avec la méthode '{self.method()}', type actuel='%s'", type(args))
            elif self.method() == "http":
                if isinstance(args, dict):
                    self._analyse_http(args)
                else:
                    self.verbose(128, f"ERR: Dictionnaire attendu avec la méthode '{self.method()}', type actuel='%s'", type(args))
            else:
                self.verbose(1, "WARNING: method not defined!")
        
        if self.list and self.level() >= 256:
            self.verbose(1024, f"Arguments stockés :")
            for key, value in self.Get_list().items():
                self.verbose(1024, f"    {key:>25} = \"{value}\"")
        
        return self
    
    def _analyse_unix(self, args: List[str]) -> None:
        """Analyse les arguments format Unix (clé=valeur)"""
        for arg in args:
            if '=' in arg:
                key, value = arg.split('=', 1)
                key = key.lower()
            else:
                key = arg.lower()
                value = ""
            
            self.list_array.extend([key, value])
            #self.list[key] = value
            self.Set(key, value)
    
    def _analyse_http(self, args: Dict[str, any]) -> None:
        """Analyse les arguments format HTTP (dictionnaire)"""
        for key, value in args.items():
            key = key.lower()
            self.list_array.extend([key, str(value)])
            #self.list[key] = str(value)
            self.Set(key, value)
    
    #def Get(self, key: str) -> str:
    def Get(self, key: str):
        """
        Récupère la valeur d'une clé
        
        Args:
            key: clé à rechercher
            
        Returns:
            Valeur associée ou chaîne vide si non trouvée
        """
        value   = ""
        if key in self.options_default:
            #if key in self.opt:
            value    = self.opt[key]
            #else: Nothing to report
        else:
            if key in self.list:
                value    = self.list[key]["value"]
#        if key == "level":
#            print("Get_LEVEL: %s, %s, value=%s" % (key,  self.list[key]["value", value]) )
        return value
    
    #def Set(self, key: str, value: str) -> str:
    def Set(self, key: str, value):
        """
        Modifie ou crée une valeur
        
        Args:
            key: clé à définir
            value: valeur à associer
            
        Returns:
            La valeur définie
        """
        self.list[key]    = {}
        if key in self.options_default:
            self.opt[key] = self.list[key]["value"] = self.lliist2[key] = type(self.options_default[key])(value)
        else:
            self.list[key]["value"] = self.lliist2[key] = value
#        if key == "level" and key in self.opt:
#            print("Se1_LEVEL: %s, %s" % (key,  self.opt[key]) )
#        if key == "level":
#            print("Se2_LEVEL: %s, %s" % (key,  self.opt[key]) )
        return value
    
    def Del(self, *keys, default: Optional[str] = "") -> int:
        """
        Returns:
            Nombre d'occurences effacées, si 0, self.__deleteds__ = []
            Number of occurences deleted

            <!> self.__deleteds__ contient une liste de valeurs effacées dans le même ordre d'apparition dans *keys
        """
        self.__deleteds__    = []
        value           = None

        for key in keys:
            #if key in self.options_default:
            if key in self.opt:
                value   = self.opt.pop(key, default)
            if key in self.list:
                value   = self.list.pop(key, default)
                # si inexistant, pop revoie default, donc on le vérifie :
                if "value" in value:
                    value   = value["value"]
            if key in self.lliist2:
                value   = self.lliist2.pop(key, default)
            if value != None:
                self.__deleteds__.append( value )
                value   = None
        return len(self.__deleteds__)
    
    # Manque de temps pour refaire la structure et surcharge entre jm_debug et Argv...
    # Ca renvoie une liste Dict pour quelle soit compatible avec les codes.py qui utilisent
    # self.list.
    def Get_list(self) -> Dict[str, any]:
        list    = {}
        for key, value in self.list.items():
            list[key]   = self.list[key]["value"]
        return list

    def Dump(self) -> Dict[str, str]:
        """Retourne une copie du dictionnaire des arguments"""
        return self.list.copy()
    
    def Exists(self, key: str) -> bool:
        """
        Vérifie l'existence d'une clé
        
        Args:
            key: clé à vérifier
            
        Returns:
            True si la clé existe, False sinon
        """
        if key in self.opt:
            return True
        return key in self.list
    
    def replace_in_opt(self, source: Dict[str, Any], from_dict: Dict[str, Any]) -> None:
        """
        Remplace les options dans source avec celles de from_dict
        UNIQUEMENT pour le format Argv => self.list[key]["value"] = value
        
        Args:
            source: dictionnaire source à modifier
            from_dict: dictionnaire contenant les nouvelles valeurs
        """
#        print("source: %s" % (source) )
#        print("from: %s" % (from_dict) )
        for key, value in from_dict.items():
            try:
                value   = value["value"]
                #self.Set(key, value) or next if :
                if key in self.options_default:
                    source[key]     = {}
                    self.opt[key]   = source[key]["value"] = value
                else:
                    #source[key] = value
                    self.Set(key, value)
            except KeyError as e:
                raise KeyError(f"WARNING: key='{key}' is no-existent in source: {e}")
            except TypeError as e:
                raise TypeError(f"WARNING: The format of the 'source' and 'from_dit' lists must be compatible with that initiated by Argv.Set: {e}")
                raise TypeError(f"ATTENTION: le format des listes 'source' et 'from_dit' doivent-être\n  compatible avec celui initié par Argv.Set : \n{e}")
    
    def Display(self, msg: Optional[str] = ""):
        if msg != "":
            print(f"**** {msg} ****")
        if "list" in vars(self):
            print("Liste des options Utilisateur self.list: %s" % (sorted(self.Get_list().items())) )
        if "opt" in vars(self):
            print("Liste des options de l'objet self.opt : %s" % (sorted(self.opt.items())) )
            print("Liste des options de la Class Argv.options_default_argv : %s" % (sorted(Argv.options_default_argv.items())) )
        if "argv" in vars(self):
            print("Liste des options du Shell self.argv : %s" % (sorted(self.argv)) )

    @classmethod
    def test(cls) -> None:
        """Fonction de test du module"""
        print("=== Test du parser Argv (Python3) ===")
        
        # Désactivation de récupération automatique des arguements passés avec le shell
        # pour tous les nouveaux objets.
        #Argv.options_default_argv["argv"]   = "disable"

        options     = {"level": 128, "prefix": "autotest> ", "list": []}
        options     = {"level": 128, "prefix": "autotest> "}
        autotest    = Argv( opt=options)

        # Test avec des arguments simulés
        test_args   = ["port=80", "file=/tmp/log.txt", "level=0", "present"]
        
        opt         = {"level": 128, "method": "unix", "list": test_args }
        print("=============================================")
        argv        = Argv( opt=opt )
        print("---------------------------------------------")
#        argv.Display()
#        exit(1)
        
        print("\nTest des méthodes:")
        print(f"Get('port'): '{argv.Get('port')}'")
        print(f"Get('file'): '{argv.Get('file')}'")
        print(f"Exists('present'): {argv.Exists('present')}")
        print(f"Exists('inexistant'): {argv.Exists('inexistant')}")
        
        argv.Set('new_key', 'new_value')
        print(f"Après Set('new_key', 'new_value'): argv.Get('new_key') renvoie => '{argv.Get('new_key')}'")
        
        print("\n--- Test avec format HTTP ---")
        http_args = {"port": "999", "file": "/tmp/truc.log", "level": "30"}
        argv2 = cls({
                        "level":    128,
                        "method":   "http",
                        "list":     http_args,
                    })
        argv2.Analyse(http_args)
        argv2.verbose(0, "L'option 'file' = '%s'", argv2.Get("file"))
        
        print("\n--- Test avec arguments système ---")
        if len(sys.argv) > 1:
            #argv3 = cls(method="unix", level=99, args=sys.argv[1:])
            argv3 = cls({
                        "level":    128,
                        "method":   "unix",
                    })
            if not argv3.Get("file"):
                print("Vous devez lancer ce programme avec l'option file='...'")
            else:
                argv3.verbose(0, "L'option 'file' = '%s'", argv3.Get("file"))




        ######################
        #   AUTOTEST Start   #
        ######################

        import json

        def cmp(msg):
            if JSON != JSON_compare:
                raise( RuntimeError( msg ) )
            return

        if argv.Exists("autotest"):
            print(f"{'-'*20} AUTOTEST START {'-'*20}")

            # Activation / Désactivation de récupération automatique des arguements passés avec le shell
            # pour tous les nouveaux objets.
            Argv.options_default_argv["argv"]   = ""

            argv    = Argv()    # class imprint, only with default options. Without sys.argv
            if argv.Get_list() != {}:
                raise RuntimeError("La liste des options utilisateurs (self.list) devrait-être vide, soit {}, elle contient plutôt : %s" % (json.JSONEncoder().encode(argv.Get_list())) )
            argv.verbose(128, "Test de contenu de argv.opt 'vide' : validé")

            JSON            = "1"
            JSON_compare    = "2" # pour avoir uine diff avec &cmd()
            for key, value in Argv.options_default_argv.items():
                if not argv.Exists( key ):
                    cmp("L'option '%s' n'existe pas dans alors que c'est le cas dans Argv.options_default" % (key) ) # options par défault incorrects
                if value != argv.Get( key ):
                    cmp("La valeur de '%s', des Argv.options_default, n'est pas la même que celle dans self.opt['%s']\n    attentu: %s\n     recues: %s" % (key, key, value, argv.Get( key )) )
            autotest.verbose(128, "Test de présence des variables par défault : validé")

            # Typing
            #for types in [ "level", "timestamp", "indent", "trace" ]: A placer, pour autotest de jm_debug
            def typing(liste, cast):
                for types in liste:
                    if type( argv.Get(types) ).__name__ != cast:
                        cmp(f"* Le type de '{types}' dans self.opt n'est pas de type '{cast}', mais '{type( argv.Get(types) ).__name__}'" )
                autotest.verbose(128, "    type %10s : validé", cast)

            autotest.verbose(128, "Test de typage des variables dans self.opt et self.list :")
            autotest.push("prefix", " " * len(autotest.prefix()))
            typing( [ "indent", "level" ], "int" )
            typing( [ "method", "argv"], "str" )
            typing( [ "list"], "list" )
            autotest.pop("prefix")

            # Typing for push / pop
            argv.push("prefix", "...> ")
            #argv.opt["prefix"]  = {"lll": "2"}
            #argv.opt["prefix"]  = ['', '....>']
            prefix          = argv.prefix()
            pre_type        = type( prefix ).__name__
            JSON            = json.dumps(argv.opt["prefix"], ensure_ascii=True, sort_keys=True, separators=(',', ':'))
            JSON_compare    = json.dumps(['', '...> '], ensure_ascii=True, sort_keys=True, separators=(',', ':'))
            if pre_type != "str" and pre_type != "list":
                raise RuntimeError(f"!   push ne stocke pas le bon type de valeur (str ou list)\n   type reçus : {pre_type}")
            autotest.verbose(128, "Test de type stocké (str ou list) par push : validé")

            if JSON != JSON_compare:
                cmp(f"!   Le contenu de self.opt['prefix'] ne correspond pas au match :\n    attentdu: {JSON_compare}\n      recues: {JSON}")
            autotest.verbose(128, "*   Test de présence des variables par défault : validé")

            #
            # Concordances entre self.opt et self.list
            #   l'un doit-être une réf de l'autre (la donné)
            #
            #autotest.push("endline", "")
            autotest.verbose(128, "Test de concordance entre self.opt et self.list :")
            autotest.push("prefix", " " * len(autotest.prefix()))
            for occurrence in autotest.list:
                if occurrence in autotest.opt:
                    autotest.verbose(128, "  occurrence '%s'  self.opt['%s'] = '%s'", occurrence, occurrence, autotest.opt[occurrence])
                    autotest.verbose(128, "  occurrence '%s' self.list['%s'] = '%s'", occurrence, occurrence, autotest.list[occurrence]["value"])
                    if autotest.opt[occurrence] != autotest.opt[occurrence]:
                        raise ValueError("The value of '%s' contained in opt.list is not the same as in self.opt[\"%s\"] see Get(), jm_debug{return() or self_opt()} to fix the problem." % (occurrence, occurrence) )
            #autotest.pop("endline")
            autotest.pop("prefix")
            autotest.verbose(128, "  réussi")

        print(f"{'-'*20} AUTOTEST End {'-'*20}")
        # Method check
        argv.Analyse( options )

        #
        #   Del, list(), tuple() et Dict.keys()
        #
        # A faire ;)

#        print("JSON        : %s" % (JSON) )
#        print("JSON_compare: %s" % (JSON_compare) )
        autotest.Display("AUTOTEST : autotest object")
        autotest.Display("AUTOTEST : Argv( emtpy )")


        #
        #   AUTOTEST End
        #



#INSERT Argvv1.py END




class Misc:
    """
    """
    def __init__(self, argv: Argv):
        self.argv       = argv
        self.success    = False
        self.stderr     = []
        self.opt        = {
                            "start":        "### ",
                            "end":          " ###",
                            "FillTitle":    "#",
                            "endline":      os.linesep,
                            }

    def Title( self, opt: Optional[List[str]] = None ):
        try:
            pos = 0
            title   = "%s " % ( opt[pos] )
            pos += 1
            if len(opt[pos]) > 0:
                title   += "for '%s'" % (opt[pos])
                title   += "='%s'" % (opt[pos+1])
                pos += 2
        except IndexError:
            None
        len_title   = len( title )
        for val in ["start", "end"]:
            #len_title   += len( self.opt.get(val, default=0 ) )
            self.opt.get("val")
            if self.opt.get(val):
                len_title   += len( self.opt.get(val) )
                start       = self.opt.get("start")
                end         = self.opt.get("end")
            else:
                misc    = Misc( self )
                len_title   += len( misc.opt.get("start") )
                start       = misc.opt.get("start")
                end         = misc.opt.get("end")
        firstLine   = self.opt.get("FillTitle", misc.opt.get("FillTitle")) * len_title # + self.opt.get("endline")
        self.verbose(1, firstLine )
        self.verbose(1, start + title + end)
        self.verbose(1, firstLine )






"""
                    DBASE full connected
"""
class Result:
    """
    """
    def __init__(self, argv: Argv):
        self.argv       = argv
        self.success    = False
        self.fields     = []
        self.data       = list()
        self.List       = []
        self.stderr     = []
        self.sql        = str()

        # SQL
        self.rowcount       = -1
        self.returns_rows   = -1

    def __repr__(self):

        Hash    = {}
        Hash["argv"]    = pprint.pformat(self.argv, depth=99)
        Hash["success"] = pprint.pformat(self.success, depth=99)
        Hash["fields"]  = pprint.pformat(self.fields, depth=99)
        Hash["data"]    = self.data
        Hash["List"]    = []
        for line in self.List:
            Hash["List"].append( pprint.pformat(line, depth=99))
        Hash["sql"]     = self.sql
        json_format = json.dumps( Hash, indent=int(self.argv.Get("indent")), ensure_ascii=False )
        return(json_format)


"""
    SQLAlchemy
"""
try:
    from sqlalchemy import create_engine, exc, text, literal
    from sqlalchemy.engine.base import Engine
except ImportError:
    print("ERREUR: La librairie sqlalchemy est requise.")
    print("Installez-la avec: pip install sqlalchemy pymysql psycopg2-binary cx_Oracle pymssql")
    exit(1)

import  base64
import  json
import  logging
import  os
import  pprint
import  datetime
from    datetime import datetime, timezone
import  uuid

class DBConnector:
    """
        self contient :
            List[]  toutes les données reçues...
            Fields  
    """
    def __init__(self, argv: Argv):
    #def __init__(self, dbuser: str, dbpassword: str, dbname: str, dbhost: str, dbport: int, dbtype: str):
        self.argv   = argv
        self.List   = [] #Argv(methode="unix", argv.level())

#db-username db-password db-url-port db-url
        self.Fields = Argv( {'method': "unix", "level": argv.level()} )
        self.dbuser = argv.Get("db-username")
        self.dbpassword = argv.Get("db-password")
        self.dbname = argv.Get("db-url-database")
        self.dbhost = argv.Get("db-url-host")
        self.dbport = argv.Get("db-url-port")
        self.dbtype = argv.Get("db").lower()
        self.engine: Engine = None
        self.stderr = []
        self._connect()

        logging.basicConfig(format="%(levelname)10s : %(message)s")
        #logging.basicConfig()
        if self.argv.level() >= 16:
            #logging.getLogger('sqlalchemy.engine').setLevel(logging.INFO)
            print("LEVEL: %d" % self.argv.level() )
            pass
        if self.argv.level() >= 256:
            logging.getLogger('sqlalchemy.engine').setLevel(logging.DEBUG)

    def url(self, dbtype: str = "") -> str:
            url         = ""
            if dbtype == "":
                dbtype  = self.dbtype
            # Construction de l'URL de connexion en fonction du type de base
            if dbtype == "mysql" or dbtype == "mariadb":
                url = f"mysql+pymysql://{self.dbuser}:{self.dbpassword}@{self.dbhost}:{self.dbport}/{self.dbname}"
            elif dbtype == "postgress" or dbtype == "postgresql":
                url = f"postgresql+psycopg2://{self.dbuser}:{self.dbpassword}@{self.dbhost}:{self.dbport}/{self.dbname}"
            elif dbtype == "oracle":
                url = f"oracle+cx_oracle://{self.dbuser}:{self.dbpassword}@{self.dbhost}:{self.dbport}/?service_name={self.dbname}"
            elif dbtype == "msql" or dbtype == "mssql":
                url = f"mssql+pymssql://{self.dbuser}:{self.dbpassword}@{self.dbhost}:{self.dbport}/{self.dbname}"
            else:
                self.stderr.append("Type de base de données non supporté : %s" % dbtype)
                #raise Exception("Type de base de données non supporté : %s" % (dbtype) )
            return url

    def _connect(self):
        """Établit la connexion à la base de données."""
        try:
            url   = self.url( self.dbtype )
            if url == "":
                return
#            if self.dbtype == "mysql" or self.dbtype == "mariadb":
#                url = f"mysql+pymysql://{self.dbuser}:{self.dbpassword}@{self.dbhost}:{self.dbport}/{self.dbname}"
#            elif self.dbtype == "postgress" or self.dbtype == "postgresql":
#                url = f"postgresql+psycopg2://{self.dbuser}:{self.dbpassword}@{self.dbhost}:{self.dbport}/{self.dbname}"
#            elif self.dbtype == "oracle":
#                url = f"oracle+cx_oracle://{self.dbuser}:{self.dbpassword}@{self.dbhost}:{self.dbport}/?service_name={self.dbname}"
#            elif self.dbtype == "msql" or self.dbtype == "mssql":
#                url = f"mssql+pymssql://{self.dbuser}:{self.dbpassword}@{self.dbhost}:{self.dbport}/{self.dbname}"
#            else:
#                self.stderr.append("Type de base de données non supporté : %s" % self.dbtype)
#                return
            self.argv.verbose(256, "url='%s'\n" % (url))
            self.argv.verbose(256, "mysql %s -u %s -p%s -h %s\n" % (self.dbname, self.dbuser, self.dbpassword, self.dbhost))

            # Création du moteur SQLAlchemy
            self.engine = create_engine(url, pool_pre_ping=True)

            # Test de la connexion
            with self.engine.connect() as conn:
                conn.execute(text("SELECT 1"))

        except exc.SQLAlchemyError as e:
            self.stderr.append("Erreur de connexion à la base de données : %s" % str(e))
            # Analyse des erreurs courantes
            error_str = str(e).lower()
            if "access denied" in error_str:
                self.stderr.append("Erreur : Identifiants incorrects (login/mot de passe).")
            elif "unknown database" in error_str:
                self.stderr.append("Erreur : La base de données '%s' n'existe pas." % self.dbname)
            elif "connection refused" in error_str or "can't connect" in error_str:
                self.stderr.append("Erreur : Impossible de se connecter à l'hôte '%s' sur le port %s." % (self.dbhost, self.dbport))
            elif "unsupported" in error_str:
                self.stderr.append("Erreur : Type de base de données non supporté ou pilote manquant.")
            else:
                self.stderr.append("Erreur inconnue : %s" % str(e))
        if self.stderr:
            for error in self.stderr:
                self.argv.verbose(1, "_connect() Erreur : %s" % error)

    def query(self, query: str, params: Optional[Dict[str, any]] = {}) -> Result:
        """
        Exécute une requête SQL.
        Retourne un dictionnaire avec :
        - 'success' : True si la requête a réussi, False sinon.
        - 'fields'  : Liste des noms de champs (si SELECT).
        - 'data'    : Liste des lignes de résultats formatées comme "field1=data1,field2=data2,..."
        - 'stderr'  : Liste des erreurs.
        - 'List'    : Liste d'objet Argv qui contient chaque ligne reçue.
        - 'sql'     : La requête SQL qui a été utilisée pour obtenir le résultat dans result.
        """
        result  = Result(self.argv)

        self.stderr = []  # Réinitialisation des erreurs
        if not self.engine:
            self.stderr.append("Erreur : Aucune connexion à la base de données.")
            result.stder    = self.stderr
            return result

        try:
            with self.engine.connect() as conn:
                if not query.endswith(";"):
                    query   += ";"
                self.argv.verbose(16, "Db_query: " + query)

                #sql_result = conn.execution_options(autocommit=True).execute(text(query), params) # pout autocommit, exit donc conn.commit()
                sql_result = conn.execute(text(query), params)
                conn.commit()

                if sql_result.rowcount <= 0: # Doit être > 0
                    self.argv.verbose(16, "The query execution is executed but no responses are returned, please check:\n Sent to SQLAlchemy: %s", query)
                    if len(params) > 0:
                        self.argv.verbose(16, "   1    its parameters: ")
                        if self.argv.level() >= 16:
                            pprint.pprint(params, indent=8)
                    #SQLAchemy +1.14: self.argv.verbose(1, "    Traitées par SQLAlchemy: %s", str(sql_result.statement))
                    #SQLAchemy +1.14: self.argv.verbose(1, "        ses paramètres: %s", sql_result.parameters)
                result.sql      = query
                result.rowcount = sql_result.rowcount

                # Si c'est une requête SELECT
                if sql_result.returns_rows:
                    result.returns_rows = sql_result.returns_rows
                    # Récupération des noms de champs
#                   #CASEDCOLE :
#                    for column in sql_result.keys():
#                        print("col=%s\n" % (column))
#                    result['fields'] = [column for column in sql_result.keys()]
                    result.fields   = list(sql_result.keys())

                    # Récupération des lignes de résultats
                    self.List   = []
                    for row in sql_result:
                        line = []
                        transaction = Argv( opt=self.argv.opt )
                        for field, value in zip(result.fields, row):
                            line.append("'%s'" % (value))
                            transaction.Set(field, value)
                        result.data.append(", ".join(line))
                        result.List.append( transaction ) # doublon de line.append()

                result.success  = True
                return result

        except exc.SQLAlchemyError as e:
            self.stderr.append("Erreur lors de l'exécution de la requête : %s" % str(e))
            result.stderr   = self.stderr
            return result
#        except Exception as e:
#            self.stderr.append("Erreur SILENCIEUSE : \n   %s" % str(e))
#            raise self.stderr.append("Erreur SILENCIEUSE : \n   %s" % str(e))

    def Display(argv: Argv, result: Result ):
        if argv.Get("format") == "list":
            argv.verbose(1, "Fields names : %s" % result.fields)
            for line in result.data:
                argv.verbose(1, "Line : [ %s ]" % line)
        if argv.Get("format") == "key":
            for line in result.List:
                for key, value in line.list.items():
                    line.verbose(1, f"'{key}' => '{value}'")
        if argv.Get("format") == "json":
            #Renvoie des doubles du premier champs...json_format = json.dumps([obj.Dump() for obj in result.List], indent=2, ensure_ascii=False)
            json_format = ""
            for line in result.List:
                json_format += json.JSONEncoder().encode(line.Dump())
            json_format = json.JSONEncoder().encode( result.List[0].list )
            json_format += "\n" + json.JSONEncoder().encode( result.List[1].list )
            json_format = json.dumps([obj.Dump() for obj in result.List], indent=2, ensure_ascii=False)
            argv.push("prefix", "")
            argv.verbose(1, '"result.List": %s\n' % json_format)
            argv.pop("prefix")

        return

    def close(self) -> bool:
        """Ferme la connexion à la base de données."""
        if not self.engine:
            self.stderr.append("Erreur : Aucune connexion active à fermer.")
            return False

        try:
            self.engine.dispose()
            return True
        except exc.SQLAlchemyError as e:
            self.stderr.append("Erreur lors de la fermeture de la connexion : %s" % str(e))
            return False







"""
            DATABASE services!
"""

def db_query(argv: Argv, query: str, params: Optional[Dict[str, any]] = {}) -> Result:

    result = Result( argv ) # values default

    if argv.Exists("real"):
        db  = DBConnector( argv )

        if len(db.stderr) <= 0:
            result = db.query( query, params )
            if result.success:
                pass
            else: #if result.success is False:
                for error in result.stderr:
                    argv.verbose(1, "<!> %s" % error)
        else:
            for error in db.stderr:
                argv.verbose(1, "<!> %s" % error )
        db.close()
    else:
        argv.verbose(1, "Dummy: " + query )
        argv.push("prefix", argv.prefix() + "    ")
        for key, value in params.items():
            argv.verbose(1, "param: %15s = %s", key, value)
        argv.pop("prefix")
    return result

def get_user( argv: Argv, query: Optional[str] = "SELECT ENABLED, USERNAME, EMAIL, ID, REALM_ID FROM USER_ENTITY" ):

    #attrib  = Argv(method="unix", level=argv.level())
    attrib  = Argv.Copy(argv)

    where   = ""
    #breakpoint()
    where   += sql_choice_user(argv)
    where   += sql_choice_realm(argv)

    where   += " AND `SERVICE_ACCOUNT_CLIENT_LINK` is NULL"

    query   = query + " WHERE 1 " + where

    result  = db_query(attrib, query)

    return result

"""
        Scroll all realms
"""
def get_realms( argv: Argv, realm: Optional[str] = None ):

    # Other : DEFAULT_ROLE=uuid, for ID to table KEYCLOAK_ROLE(ID) ->  SELECT NAME FROM KEYCLOAK_ROLE WHERE ID="DEFAULT_ROLE"
    query   = "SELECT NAME, ID FROM REALM"

    where   = ""
    if realm is not None:
        where   += ("AND `NAME` = '%s'" % (realm))

    query   = query + " WHERE 1 " + where + ";"
    #query   += ";"
    result  = db_query(argv, query)
    return result

def password( argv: Argv ) -> bool:
    """
    """
    real    = False
    result  = get_user(argv, query="SELECT ID FROM USER_ENTITY")
    if len(result.List) > 0:
        for find in result.List:
            #recup ID
            result_argon2   = Argon2( argv )
            query_update                    = sql_update_query( argv )
            result_argon2["created_date"]   = str(int(datetime.now( timezone.utc ).timestamp() * 1000 ))# float y.xx ->int y
            result_argon2["user_id"]        = find.Get('ID')
 
            result_update   = db_query(argv, query=query_update, params=result_argon2)

            if result_update.success or not argv.Exists("real"):
                argv.verbose(4, "Password change succesful for : '%s'", argv.Get("user"))
                if argv.Exists("forcechange"):
                    find.Set("forcechange", argv.Get("forcechange"))
                if argv.Exists("real"):
                    find.Set("real", argv.Get("real"))
                password_change_request( find )
            else:
                argv.verbose(4, "Password change FAIL for : '%s'", argv.Get("user"))
#        if real:
#            argv.Set("real", "")
    else:
        argv.verbose(1, "User '%s' not found", argv.Get("user"))

def password_change_request(argv: Argv) -> bool:
    ret = False
    if argv.Exists("forcechange"):
        query   = f"INSERT INTO USER_REQUIRED_ACTION (USER_ID, REQUIRED_ACTION) VALUES ('{argv.Get('ID')}', 'UPDATE_PASSWORD')"
        result_update   = db_query(argv, query=query)
        argv.push("prefix", "")
        argv.push("endline", "")
        argv.verbose(4, "Force password change on next login:")
        argv.pop("endline")
        if result_update.success or not argv.Exists("real"):
            argv.verbose(1, " succesful for '%s'", argv.Get("user"))
            ret = True
        else:
            argv.verbose(1, " FAIL for : '%s'", argv.Get("user"))
            unimportant_mistmake    = f"Duplicate entry 'UPDATE_PASSWORD-{argv.Get('ID')}'"
            for tmp in result_update.stderr:
                print("----> %s" % tmp)
                if tmp.replace("\\", "").lower().find(unimportant_mistmake):
                    argv.verbose(1, "WARNING:   This is a duplication, it may not be a problem, check the logs for more details...")
        argv.pop("prefix")
    return ret

def activate_disabled(argv: Argv) -> bool:
    """
 Activa / Disabled user
    """
    real    = False
    result  = get_user(argv)
    if len(result.List) > 0:

        status  = "1"
        if argv.Exists("activate") or argv.Exists("enable"):
            status  = "1"
        if argv.Exists("disabled") or argv.Exists("enable"):
            status  = "0"

        for find in result.List:
            #recup ID
            result_argon2   = {}
            query_update                    = sql_update_activate( argv )
#            result_argon2["created_date"]   = str(int(datetime.now( timezone.utc ).timestamp() * 1000 ))# float y.xx ->int y
#            query_update                    += " AND CREATED_DATE = :created_date" # TABLE CREDENTIAL
            result_argon2["user_id"]        = find.Get('ID')
            result_argon2["enable"]         = status
 
            #argv.Del("real") # test
            result_update   = db_query(argv, query=query_update, params=result_argon2)

            txt = "Activate/Disable status change"
            if result_update.success or not argv.Exists("real"):
                argv.verbose(1, "%s succesful for : '%s'", txt, argv.Get("user"))
                if argv.Exists("forcechange"):
                    find.Set("forcechange", argv.Get("forcechange"))
                if argv.Exists("real"):
                    find.Set("real", argv.Get("real"))
                password_change_request( find )
            else:
                argv.verbose(1, "txt FAIL for : '%s'", txt, argv.Get("user"))
    else:
        argv.verbose(1, "User '%s' not found", argv.Get("user"))

def sql_update_query( argv: Argv ):
    update_query = ("UPDATE CREDENTIAL SET SECRET_DATA = :secret_escaped, CREDENTIAL_DATA = :credential_escaped, `CREATED_DATE`= :created_date WHERE USER_ID = :user_id AND TYPE = 'password'")
    return update_query

def sql_update_activate( argv: Argv ):
    update_query = ("UPDATE USER_ENTITY SET ENABLED = :enable WHERE ID = :user_id")
    return update_query

def sql_choice_user(argv, where=""):
    if argv.Exists("user"):
        where   += (" AND `USERNAME` = '%s'" % (argv.Get("user")) )
    return where

def sql_choice_realm(argv, where=""):
    if argv.Exists("realm"):
        result_realms   = get_realms( argv, argv.Get("realm") )
        if result_realms.success and len(result_realms.List) > 0:
            #where   += ("`REALM_ID` = (SELECT ID FROM REALM WHERE `NAME`='%s')" % (argv.Get("realm")) )
            where   += (" AND `REALM_ID` = '%s'" % ( result_realms.List[0].Get( "ID" ) ))
            #DBConnector.Display( argv, result_realms )
        else:
            argv.verbose(1, "<!> This '%s' does not existing in the list 'realms'" % (argv.Get("realm")))
    return where




"""
                    Argon2()
"""

from    datetime import datetime, timezone

try:
    import argon2
    from argon2 import PasswordHasher
    from argon2.low_level import hash_secret_raw, Type
except ImportError:
    print("ERREUR: La librairie argon2-cffi est requise.")
    print("Installez-la avec: pip install argon2-cffi")
    exit(1)

def generate_keycloak_argon2_hash(password, 
                                 time_cost=5, 
                                 memory_cost=7168, 
                                 parallelism=1, 
                                 hash_length=32):
    """
    Génère un hash Argon2id compatible avec Keycloak 26.3.2
    
    Paramètres basés sur votre CREDENTIAL_DATA :
    - time_cost (iterations): 5
    - memory_cost (memory): 7168 KB
    - parallelism: 1
    - hash_length: 32 bytes
    - type: Argon2id
    - version: 1.3 (19)
    """
    
    # Génération du salt (16 bytes par défaut pour Keycloak)
    salt = os.urandom(16)
    
    # Calcul du hash Argon2id avec les paramètres exacts
    hash_bytes = hash_secret_raw(
        secret=password.encode('utf-8'),
        salt=salt,
        time_cost=time_cost,
        memory_cost=memory_cost,
        parallelism=parallelism,
        hash_len=hash_length,
        type=Type.ID,  # Argon2id
        version=19  # Version 1.3
    )
    
    # Encodage en base64
    salt_b64 = base64.b64encode(salt).decode('utf-8')
    hash_b64 = base64.b64encode(hash_bytes).decode('utf-8')
    
    # Format JSON pour SECRET_DATA (identique à votre format existant)
    secret_data = {
        "value": hash_b64,
        "salt": salt_b64
    }
    
    # Format JSON pour CREDENTIAL_DATA (exactement comme votre exemple)
    credential_data = {
        "hashIterations": time_cost,
        "algorithm": "argon2",
        "additionalParameters": {
            "hashLength": [str(hash_length)],
            "memory": [str(memory_cost)],
            "type": ["id"],
            "version": ["1.3"],
            "parallelism": [str(parallelism)]
        }
    }
    
    return {
        "secret_data": json.dumps(secret_data, separators=(',', ':')),
        "credential_data": json.dumps(credential_data, separators=(',', ':')),
        "id": str(uuid.uuid4())
    }

def verify_argon2_hash(password, secret_data_json, credential_data_json):
    """
    Vérifie si un mot de passe correspond au hash stocké
    Utile pour tester votre génération
    """
    try:
        secret_data = json.loads(secret_data_json)
        credential_data = json.loads(credential_data_json)
        
        # Extraction des paramètres
        stored_hash = base64.b64decode(secret_data['value'])
        salt = base64.b64decode(secret_data['salt'])
        
        params = credential_data['additionalParameters']
        time_cost = credential_data['hashIterations']
        memory_cost = int(params['memory'][0])
        parallelism = int(params['parallelism'][0])
        hash_length = int(params['hashLength'][0])
        
        # Recalcul du hash avec les mêmes paramètres
        computed_hash = hash_secret_raw(
            secret=password.encode('utf-8'),
            salt=salt,
            time_cost=time_cost,
            memory_cost=memory_cost,
            parallelism=parallelism,
            hash_len=hash_length,
            type=Type.ID,
            version=19
        )
        
        return computed_hash == stored_hash
        
    except Exception as e:
        cls.verbose(10, f"Error while verifying: {e}")
        return False

def Argon2(argv: Argv):
    
    result  = {}
    try:
        if not argv.Exists("user"):
            raise ValueError("Variable 'user' is not defined")
        elif argv.Get("user") == '':
            raise ValueError("Variable 'user' is empty")

    except ValueError as e:
        argv.verbose(0, "%s" % (e) )
        argv.verbose(0, "%s" % (e) )
        exit(255)

    argv.verbose(16, f"Génération du hash Argon2id avec les paramètres Keycloak...")
    
    # Saisie du mot de passe
    if argv.Exists("password") is not True or len(argv.Get("password")) <= 0:
        argv.Set("password", input("Enter the new password : ").strip())
    
    # Generating data with exact parameters
    result = generate_keycloak_argon2_hash(
        password=argv.Get("password"),
        time_cost=5,           # hashIterations
        memory_cost=7168,      # memory en KB
        parallelism=1,         # parallelism
        hash_length=32         # hashLength en bytes
    )
    
    argv.verbose(16, "%20s : %s", "ID of credential", result['id'])
    argv.verbose(16, "%20s : %s", "SECRET_DATA", result['secret_data'])
    argv.verbose(16, "%20s : %s", "CREDENTIAL_DATA", result['credential_data'])
    
    # Escaping apostrophes for SQL
    result["secret_escaped"]        = result['secret_data'].replace("'", "''")
    result["credential_escaped"]    = result['credential_data'].replace("'", "''")
    
    # Verification test
    is_valid = verify_argon2_hash(argv.Get("password"), result['secret_data'], result['credential_data'])
    argv.verbose(16, f"Hash verification : {'✓ SUCCESS' if is_valid else '✗ FAIL'}")

    return result





"""
    Yaml
"""

try:
    import re
    import yaml
except ImportError:
    print("ERREUR: La librairie PyYAML est requise.")
    print("Installez-la avec: pip install PyYAML")
    exit(1)

"""
    Attempts to read the contents of the docker-compose.yml file without informing the user.

    If the shell option, or in opt={...}, contains ["dcy=docker-compose_style.yml" | dcy ], it informs the user of:
        - Missing file
        - A variable not found
"""
def yaml_suck(self, file=""):
    ret = False

    if not self.Exists("dcy"): # If 'dcy' not defined, level 8 for debugg, otherwise level default or chosen by the user
        self.push("level", 8)
    #
    # Reading yaml file
    #
    try:
        with open(file, "r") as file:
            config      = yaml.safe_load(file)
            ret         = True

    except FileNotFoundError as e:
        if self.Exists("dcy"):
            self.verbose(1, "File not found '%s'", file)
            raise FileNotFoundError ("File not found '%s'" % file)
    except yaml.YAMLError as exc:
        if self.Exists("dcy"):
            self.verbose(1, "Error interpreting Yaml file '%s' : %s", file, exc)
    except Exception as e:
        self.verbose(1, "unknown error encountered while opening file '%s' : '%s'", file, e)

    if ret:
        #
        #   Init management lists
        #
        #       dcy.tmp        To return discovered variables.
        #       dcy.tmp.yaml   contents of docker-compose.yml
        #       self.dcy       Contains the variables found in the Yaml file.
        #       self.dcy       To return the variables, in the correct format, discovered in the .yml.
        #       self.dcy.yaml       Contents of docker-compose.yml

        opt         = self.opt.copy()
        opt["argv"]     = "disable" # <!> disable analyse  opt["list"]
        opt["list"]     = {
                            #               KC_VARIABLES
                            "dburl":        "KC_DB_URL",
                            "dbname":       "KC_DB_URL_DATABASE",
                            "dbuser":       "KC_DB_USERNAME",
                            "dbpassword":   "KC_DB_PASSWORD",
                            "dbhost":       "KC_DB_URL_HOST",
                            "dbport":       "KC_DB_URL_PORT",
                            "dbdriver":     "KC_DB_DRIVER",
                            "dbtype":       "KC_DB",
                            "hostname":     "KC_HOSTNAME",

                            "health":       "KC_HEALTH_ENABLED",
                            "metrics":      "KC_METRICS_ENABLED",
                            #"dboptions":    "",
                            #"":   "",
                        }
        kc_opt  = {
                    #
                    #                   KC_Option
                    "dburl":        "db-url",
                    "dbname":       "db-url-database",
                    "dbuser":       "db-username",
                    "dbpassword":   "db-password",
                    "dbhost":       "db-url-host",
                    "dbport":       "db-url-port",
                    "dbdriver":     "db",
                    "dbtype":       "db-driver",

                    "health":       "health-enabled",
                    "metrics":      "metrics-enabled",
                    }

        opt["method"]  = "http"
        dcy_tmp        = Argv( opt )
        dcy_tmp.yaml   = config
 

        self.dcy            = Argv() # par certain de garder la double liste./..
        self.dcy.yaml       = config
        self.dcy.Del("argv", 'level', 'real', 'trace', 'dcy')
        #self.dcy.Del( Argv.options_default_argv.keys, jm_debug.options_default_jm.keys )

#        for key, value in self.dcy.Get_list().items():
#            print("self.list  :k=%10s, v=%s" % (key, value) )
#        for key, value in self.dcy.opt.items():
#            print("self.opt   :k=%10s, v=%s" % (key, value) )
#        print(self.opt)
        try:
            if dcy_tmp.yaml["services"]["keycloak"]["environment"]:

                #
                # Finding variables in docker-compose.yml
                # Retrieving variables from docker-compose.yml
                #
                for key, value in dcy_tmp.Get_list().items():
                    # If the dcy option isn't present, there's no point
                    # bothering the user; they haven't asked for anything,
                    # so we won't tell them anything :)
                    # In this case, we definitely don't replace their variables!
                    #   This procedure, although useless at first abortion, serves this purpose!
                    try:
                        dcy_tmp.Set( key, value)
                        for kc_var, kc_value in dcy_tmp.yaml["services"]["keycloak"]["environment"].items():
                            if kc_var == value:
                                # Ajout dans les DEUX listes mais pas certains de garder...
                                if key in kc_opt:
                                    self.Set( kc_opt[ key ], kc_value)
                                    self.dcy.Set( kc_opt[ key ], kc_value)
                                else:
                                    self.Set( key, kc_value)
                                    self.dcy.Set(key, kc_value)
                            #print("__k= %s,    v=%s" %(key, value) )
                    except KeyError as e:
                        self.verbose(1, "Error fatal environment, not find '%s' in file '%s'", kc_opt[ key ], file)
                        if not self.Exists("dcy"): # Nor do we bother him by blocking a procedure that he has not specified he needs!
                            raise(f"Error fatal environment, not find '{kc_opt[ key ]} in file '{file}'")

                #
                # Retrieving variables from docker-compose.yml
                #

                # dburl, priority
                if self.dcy.Exists("db-url"):
                    regex   = re.compile(r'^(?P<dbtype>\w+):(?P<dbdriver>\w+):\/\/(?P<dbhost>(?:(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)|([\w\.\-]+)|(([0-9a-fA-F]{1,4}:){7}[0-9a-fA-F]{1,4}|([0-9a-fA-F]{1,4}:){1,7}:|([0-9a-fA-F]{1,4}:){1,6}:[0-9a-fA-F]{1,4}|([0-9a-fA-F]{1,4}:){1,5}(:[0-9a-fA-F]{1,4}){1,2}|([0-9a-fA-F]{1,4}:){1,4}(:[0-9a-fA-F]{1,4}){1,3}|([0-9a-fA-F]{1,4}:){1,3}(:[0-9a-fA-F]{1,4}){1,4}|([0-9a-fA-F]{1,4}:){1,2}(:[0-9a-fA-F]{1,4}){1,5}|[0-9a-fA-F]{1,4}:((:[0-9a-fA-F]{1,4}){1,6})|:((:[0-9a-fA-F]{1,4}){1,7}|:)|fe80:(:[0-9a-fA-F]{0,4}){0,4}%[0-9a-zA-Z]{1,}|::(ffff(:0{1,4}){0,1}:){0,1}((25[0-5]|(2[0-4]|1{0,1}[0-9]){0,1}[0-9])\.){3}(25[0-5]|(2[0-4]|1{0,1}[0-9]){0,1}[0-9])|([0-9a-fA-F]{1,4}:){1,4}:((25[0-5]|(2[0-4]|1{0,1}[0-9]){0,1}[0-9])\.){3}(25[0-5]|(2[0-4]|1{0,1}[0-9]){0,1}[0-9])))\/(?P<dbname>\w+)\??(?P<dboptions>.*)?', re.VERBOSE)
                    #OKregex   = re.search(r'^(?P<driver>\w+):(?P<dbtype>\w+):\/\/(?P<dbhost>(?:(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)|([\w\.\-]+))\/(?P<dbbase>\w+)\??(?P<dboptions>.*)?', self.dcy.Get("dburl") )
                    regex   = regex.search(self.dcy.Get("db-url"))
                    if regex:
                        self.verbose(256, "dburl find: %s", regex.groups() )
                        regex_groups    = regex.groups()
                        #
                        # Recherche de concordance entre less groupes trouvés et les noms des variables recherchées
                        #
                        try:
                            for gr in ["dbdriver", "dbtype", "dbhost", "dbname" ]:  # "dboptions" => Optional
                                self.Set( kc_opt[ gr ], regex.group(gr))
                                #self.Set( gr, regex.group(gr))
                                self.verbose(256, "RegexURL:  groupe trouvé: %s", regex.group( gr) )
                        except IndexError as e:
                            if ( str(e.args)).find("no such group"):
                                self.verbose(1, "Error fatal match name '%s' not found in regex, from dburl: %s", gr, self.dcy.Get("dburl"))
                            ret = False
                #for kc_var, kc
                if DBConnector.url( self, self.Get("db") ) == "":
                    self.verbose(1, "Error fatal environment, db type='%s' is not a recognized pilot", self.Get("db") )
                    if self.Exists("dcy"): # demande user, donc error FATAL
                        raise Exception("Error fatal environment, db type='%s' is not a recognized pilot" % (self.Get("db")) )
        except KeyError as e:
            self.verbose(1, "Error fatal environment, not find path /services/keycloak/environment in file '%s'", file)

#        pprint.pprint( self.dcy.list )
#        pprint.pprint( self.list )

    if not self.Exists("dcy"): # If 'dcy' not defined, level 8 for debugg, otherwise level default or chosen by the user
        self.pop("level")
    return ret






"""
        MAIN
"""

def main():
    """Point d'entrée principal"""
    mysql   = [ ]
    real_mod= [ "real",] # 0 for display cmd SQL, ...

    format  = [ "json", "list", "key" ]

    # Options for jm_debug / Argv Class
    opt     = {
            # For jm_debug&
                "level":        2,
                "prefix":       "=> ",
                #"argv":         "disable",
                #"trace":        1,
                #"log_file":     "/tmp/test.txt",
            # for Argv
                #"list":         sys.argv[1:] + mysql + real_mod,
                "list":         sys.argv[1:] + real_mod,
                "method":        "unix",
                #"real":         "",
                "format":       "list",
                "indent":       4,
            # for keyc-tools
            }


    argv        = Argv(opt=opt)
    argv.stderr = []
    argv.dcy    = None  # Pour docker-compose.yml
    result      = Result(argv)


    if argv.Exists("autotest"):
        Argv.test()
        exit(0)

    if argv.Exists("dcy") and argv.Get("dcy") != "": # docker-compose.yml priority on argv options
        dcy_file = argv.Get("dcy")
    else:
        dcy_file = "docker-compose.yml"
    if yaml_suck(argv, dcy_file):
        argv.verbose(128, "Lecture réussi de %s", dcy_file)
        #for key, value in argv.dcy.yaml["services"]["environment"].items():
    del dcy_file
    if argv.dcy != None:
        argv.dcy.Del( *list(Argv.options_default_argv.keys()), *list(jm_debug.options_default_jm.keys()) )

    #
    #   HELP  && SAMPLE
    #
    if argv.Exists("help"):
        output  = f"""
Help (version 1.0)
    Syntax :
        {sys.argv[0]} help | user="" | password=""

        sample      Scroll sample method for change password a of user unique

    Usage keycloak service
        user        is required
        password    new password
                    if 'new password' is omitted, a request is made on STDIN

        forcechange Obligation to change password upon first login.

        get_user    Displays users from all realms.
                    If realm='realm_name', then displays only those from the realm
        realms      Scroll all realms
        realm       Choice realm
        activate    Activate user
        disabled    Disable user

    Display mode
        format      list | key | json
        prefix      :ascii:
        endline     \n
    Help
        help        This help

    Usage Database 
        dbhost      localhost
        dbport      3306
        dbtype      mysql | mariadb | postgress | oracle | msql | mssql
        dbname      Database_name
        dbuser      user_name
        dbpassword  xxxxx

    Debug
        level       rage 0 to 256
                    1   messages users
                    16  for SQL debugging
                    128 misc...
                    256 all debugging...
        trace       0 | 1
                    or +oo for N last chars : trace=20 to display the last 10 characters of the trace


Actual key/value :
    level={argv.level()}

        """
        argv.verbose(1, output)

        if argv.level() >= 128:
            argv.verbose(128, "Arguments parsed from the command line and options defaults:")
            output  = f"""
      in shell command :

"""
            for key, value in sorted(argv.Get_list().items()):
                argv.verbose(1, "___%20s = '%s'", key, value)

    if argv.Exists("sample"):
        output  = f"""
{sys.argv[0]} realm=master user='admin' password=x12c3v4
    (EN) Change the password of the user 'admin' belonging to the realm 'master'
    (FR) Change le password de l'utilisateur 'admin' appartenant au realm 'master'

{sys.argv[0]} user=admin password=x12c3v4
    (EN) Change the password of users yet the USERNAME 'admin' in all realms.
    (FR) Change le password des utilisateurs pourtant le USERNAME 'admin' dans tous les realms.

    <!> Remember to restart the Keycloak server for this change to take effect!
"""
        argv.push("prefix", "    ")
        Misc.Title(argv, ["simple example of password change."] )
        argv.verbose(1, output)
        argv.pop("prefix")


    #
    #  VARIABLES && CMD
    #
    if argv.Exists("format") is False:
        argv.Set("format", "list")
    elif not argv.Get("format") in format:
        Help=""
        for tmp in format:
            if Help != "":
                Help    += " | "
            Help    += tmp
        argv.verbose(1, "the format argument is not recognized, here is what is allowed : %s" % Help)
        exit(255)

    if argv.Exists("real"):
        argv.verbose(256, "### Real mode, commands will be executed\n")

    if argv.Exists("realm"):
        if argv.Get("realm") == "":
            argv.verbose(1, "<!> realm must not be empty\n")

    if argv.Exists("realms"):
        Misc.Title(argv, [ "List of", "realms" ] )
        result  = get_realms(argv)
        DBConnector.Display( argv, result )

    if argv.Exists("get_user"):
        opt = ["List of", "users"]
        if argv.Exists("realm"):
            opt.append( "realm" )
            opt.append( argv.Get("realm") )
        Misc.Title(argv, opt)
        result  = get_user(argv)
        if argv.Exists("user") and result.rowcount == 0:
            argv.verbose(1, "User '%s' not found", argv.Get("user"))
        else:
            DBConnector.Display( argv, result )


    if argv.Exists("password") or argv.Exists("activate") or argv.Exists("disabled") or argv.Exists("enable"):
        if argv.Exists("user"):
            if argv.Exists("password"):
                Misc.Title(argv, opt=["Change password "])
                password( argv )

            if argv.Exists("activate") or argv.Exists("disabled") or argv.Exists("enable"):
                Misc.Title(argv, opt=["Change status "])
                activate_disabled( argv )
        else:
            argv.verbose(1, ["'user' arguemnt missing"])


#        if argv.Exists(""):
#            Argon2(argv)

if __name__ == "__main__":
    main()
