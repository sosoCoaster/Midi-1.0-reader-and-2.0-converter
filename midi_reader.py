"""
    Son Numerique - TP1 1.1 & 1.2
    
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

#  -  -  -  Exercice 1.1  -  -  -  -  -  -  -  - 

def list_all_midiInOut():
    midiIn_list = rtmidi.RtMidiIn()
    midiOut_list = rtmidi.RtMidiOut()
    
    #MIDI IN
    if((midiIn_list.getPortCount() == 0)):
        print("\nNO MIDI In")
    else:
        print("\nList MIDI IN:")
        for i in range(midiIn_list.getPortCount()):
            print(midiIn_list.getPortName(i))
        
    #MIDI OUT
    if((midiOut_list.getPortCount() == 0)):
        print("\nNO MIDI OUT")
    else:
        print("\nList MIDI OUT:")
        for i in range(midiOut_list.getPortCount()):
            print(midiOut_list.getPortName(i))
    
#  -  -  -  Exercice 1.2  (File d'attente)-  -  -  -  -  -  -  -    

def readMessage(midi,port):
    message = midi.getMessage()
    if (message):
        if(message.isNoteOn()):
            print("Port ",port," | Note On | Channel: ",message.getChannel()," | Note: ",message.getMidiNoteName(message.getNoteNumber())," | Velocity: ", message.getVelocity())
        elif(message.isNoteOff()):
            print("Port ",port," | Note Off | Channel: ",message.getChannel()," | Note: ",message.getMidiNoteName(message.getNoteNumber()))
        elif(message.isController()):
            print("Port ",port," | Control Change | Channel: ",message.getChannel()," | Number: ", message.getControllerNumber()," | Value: ", message.getControllerValue())
        else:
            print(hex(message.getRawData()[0]))


def select_portToRead():
    midiIn_list = rtmidi.RtMidiIn()
    port_number = int(input("Choose port number to read: "))
    print("Reading port", port_number)
    midiIn_list.openPort(port_number)
    midiIn_list.ignoreTypes( 0, 0, 0 )
    while 1:
        readMessage(midiIn_list,port_number)

#  -  -  -  Exercice 1.3  -  -  -  -  -  -  -  -  -  -  -  -  -

def midi1_to_midi2(midiMessage):
    messagetype = 0b0010
    
    
#  -  -  -  -  -  -  -  -  -  -  Programme Principale -  -  -  -  -  -  -  -  -  -  -  -

list_all_midiInOut()

select_portToRead()


