import time
import sys
from colorama import init, Fore, Style

init(autoreset=True)

lyrics = [

    "Ngại ngùng không thể cất lời","",
   
    "Yêu em thế nhưng ở tận trong trái tim này","",
   
    "Thương em không điểm dừng","",
    
    "Chỉ mong được một lần ở bên","",
    
    "Làm mờ đi vết thương ai mang đến","",
    
    "Chỉ là ngọn cỏ ven đường","",

    "Sao có thể với mây","",
    
    "Một tình cảm vùi chôn dưới đáy lòng này","",
    
    "Khi yêu ai chẳng cần đúng sai","",

    "Chẳng cần ngày mai"
]

delays = [
    [0.2, 16.0, 0.0, 0.0, 0.0, 0.0],
    [0.0, 0.0, 0.0, 0.0, 5.68, 0.0, 0.0, 0.0, 0.0, 0.0],
    [0.0, 0.0, 0.0, 6.18, 0.0],
    [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],
    [0.0, 0.0, 0.0, 0.0, 6.66, 0.0, 0.0],
    [0.0, 7.32, 0.0, 0.38, 0.0],
    [8.38, 0.0, 0.0, 17.12, 0.0],
    [0.0, 10.38, 0.0, 0.0, 0.0, 20.28, 0.0, 0.0, 0.0],
    [17.26, 0.0, 10.14, 10.78, 0.0, 0.0, 0.0],
    [0.0, 0.0, 0.0, 7.1]
]


def display_lyrics():
    """Display lyrics with typewriter effect"""
    try:
        print("\033[2J\033[H", end="")
        
        for i, line in enumerate(lyrics):
            if i >= len(delays):
                current_delays = [0.3]
            else:
                current_delays = delays[i]
            
            if not line.strip():
                time.sleep(current_delays[0] if current_delays else 1.0)
                continue
            
            words = line.split()
            
            if len(current_delays) < len(words):
                last_delay = current_delays[-1] if current_delays else 0.3
                current_delays.extend([last_delay] * (len(words) - len(current_delays)))
            elif len(current_delays) > len(words):
                current_delays = current_delays[:len(words)]
            
            sys.stdout.write("\r" + " " * 100 + "\r")
            sys.stdout.flush()
            
            current_line = ""
            for j, word in enumerate(words):
                current_line += word + " "
                sys.stdout.write("\r" + Fore.YELLOW + current_line + Style.RESET_ALL)
                sys.stdout.flush()
                
                if j < len(current_delays):
                    time.sleep(current_delays[j])
                else:
                    time.sleep(0.3)  
            
            time.sleep(0.5)
        
            print()
        

        print(f"\n{Fore.CYAN}--- End ---{Style.RESET_ALL}")
        
    except KeyboardInterrupt:
        print(f"\n{Fore.RED}Display interrupted by user{Style.RESET_ALL}")
    except Exception as e:
        print(f"\n{Fore.RED}Error: {e}{Style.RESET_ALL}")

if __name__ == "__main__":
    
    time.sleep(1)
    display_lyrics()