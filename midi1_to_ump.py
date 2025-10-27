"""
    Son Numerique - TP1 UMP
    
    CHAREF Sohel & COPLEY Dimitri - 4A AVM 2024-25
"""
#Note : Effacer la memoire python -> quit()

#  -  -  -  -  -  -  -  -  -  -  Bibliotheques  -  -  -  -  -  -  -  -  -  -  -  -
import rtmidi
"""
MIDI API:

Windows:
    - Actuel: MME (WinMM) => MIDI 1.0
    - Windows UMP Service (2025 ?) => MIDI 1.0 & 2.0
    
MacOS:
    - CoreMIDI => MIDI 1.0 & ''2.0''
    
Linux:
    - ALSA => MIDI 1.0 & 2.0
    - JACK => MIDI 1.0 & 2.0
    
Projets d'uniformisation pour chaque OS:
    - RTMIDI    => C/C++
    - PORTMIDI  => C/C++
"""

#  -  -  -  -  -  -  -  -  -  -  -  Fonctions   -  -  -  -  -  -  -  -  -  -  -  -

## -  -  -  Exercice 1.1  -  -  -  -  -  -  -  - 

def read_midilist(midi_list): 
    #MIDI IN
    if((midiIn_list.getPortCount() == 0)):
        print("\nNO MIDI In")
        return False
    else:
        print("\nList MIDI IN:")
        for i in range(midiIn_list.getPortCount()):
            print(midiIn_list.getPortName(i))
        return True
    
## -  -  -  Exercice 1.2  (File d'attente)-  -  -  -  -  -  -  -    

def selectPortToRead(midi_list):
    if(read_midilist(midi_list)):
        port_number = int(input("\nChoose port number to read: "))
        print("\nReading port", port_number)
        midiIn_list.openPort(port_number)
        midiIn_list.ignoreTypes( 0, 1, 0 )
        return 1
    else:
        return -1

## -  -  -  Exercice 1.3  -  -  -  -  -  -  -  -  -  -  -  -  -

def midi1_to_ump(midiMessageIn):
    #midimessage variable is the raw data
    if(midiMessageIn):
        midiMessage = midiMessageIn.getRawData()
        #Debug test with Channel Voice print("og:",hex(midiMessage[0]),hex(midiMessage[1]),hex(midiMessage[2]))
        #UMP Header 
        size_midi_message = int(len(midiMessage))
        ump_head = 0x0
        if((hex(midiMessage[0])  >= hex(0x80)) and (hex(midiMessage[0])  < hex(0xf0))):
            #Channel Voice | Has group
            ump_head = 0x20+0x1
        elif((hex(midiMessage[0]) == hex(0xf0)) and (midiMessage[size_message-1]) == hex(0xf0)):
            #SysEx | No group
            ump_head = 0x30
        elif(hex(midiMessage[0]) > hex(0xf0)):
            #Real Time OR Sys Commun | Has group
            ump_head = 0x10+0x1
        else:
            return -1
        
        #Create UMP message
        ump_message = ump_head*pow(16,(size_midi_message*2))
        for i in range(0,size_midi_message):
            ump_message = ump_message + int(midiMessage[i])*pow(16,2*(size_midi_message-i-1))
        
        #UMP message in hex format
        print(hex(ump_message),'\n')
        
        
#  -  -  -  -  -  -  -  -  -  -  Programme Principale -  -  -  -  -  -  -  -  -  -  -  -

midiIn_list = rtmidi.RtMidiIn()
selectPortToRead(midiIn_list)

while(1):
    midi1_to_ump(midiIn_list.getMessage())
