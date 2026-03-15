#GraceGame_alpha-test_ver_0. Made by PYS3301man.
#제작기간 = 시작: 2026-03-14 | 종료: 2026-XX-XX
import time, random, pygame, sys, os

#함수 재호출 간편화
Vt_CoGaMd = 0
Vt_CoItms = 0

#선택된
StedMode = 0
StedItem = 0

#오브젝트
I_U_TtIt = ['Test']
I_L_BtIt = ['Best']
UnLkItms = [I_U_TtIt]
LkItms = [I_L_BtIt]

def StGame():
    print('==' * 10)
    print('''[게임 시작]
게임을 시작합니다.
0을 입력하여 돌아가기''')
    strt = input('입력: ')
    if strt == '0':
        return CoItms()
    else :
        print('STARTED')

def CoItms():
    global Vt_CoGaMd, Vt_CoItms, StedItem, UnLkItms
    if Vt_CoItms == 0:
        print('==' * 10)
        print('''[아이템 선택]
필요한 아이템 선택''')
        for i in range(len(UnLkItms)):
            print(f'{i+1}. {UnLkItms[i][0]}')
        print('0. 돌아가기')
        try: slct = int(input('숫자 입력: '))
        except:
            Vt_CoItms += 1
            return CoItms()
        if 1 <= slct <= len(UnLkItms):
            StedItem = UnLkItms[slct-1]
            Vt_CoItms = 0
            return StGame()
        if slct == 0:
            Vt_CoItms = 0
            Vt_CoGaMd = 0
            return CoGaMd()
        else: return CoItms()
    elif Vt_CoItms <= 1:
        try: slct = int(input('오류-숫자를 다시 입력해 주세요: '))
        except: return CoItms()
        if 1 <= slct <= len(UnLkItms):
            StedItem = UnLkItms[slct-1]
            Vt_CoItms = 0
            return StGame()
        if slct == 0:
            Vt_CoItms = 0
            Vt_CoGaMd = 0
            return CoGaMd()

def CoGaMd():
    global Vt_CoGaMd, StedMode
    if Vt_CoGaMd == 0:
        Vt_CoGaMd += 1
        print('==' * 10)
        print('''[게임모드 선택]
1. Grace Mode: 기본 모드. 지혜와 힘과 속도가 균형적으로 필요합니다.
2. Fury Mode: 진노 모드. 빠른 속도와 순발력이 필요합니다.
3. Reflection Mode: 퍼즐 모드. 평강하지만 고뇌 역시 필요합니다
0. 돌아가기''')
        slct = input('숫자 입력: ')
        if slct == '1':
            StedMode = 0
            Vt_CoGaMd = 0
            return CoItms()
        elif slct == '2':
            StedMode = 1
            Vt_CoGaMd = 0
            return CoItms()
        elif slct == '3':
            StedMode = 2
            Vt_CoGaMd = 0
            return CoItms()
        if slct == '0':
            Vt_CoGaMd = 0
            return MaMe()
        else: return CoGaMd()
    elif Vt_CoGaMd <= 1:
        slct = input('오류-숫자를 다시 입력해 주세요: ')
        if slct == '1':
            StedMode = 0
            Vt_CoGaMd = 0
            return CoItms()
        elif slct == '2':
            StedMode = 1
            Vt_CoGaMd = 0
            return CoItms()
        elif slct == '3':
            StedMode = 2
            Vt_CoGaMd = 0
            return CoItms()
        if slct == '0':
            Vt_CoGaMd = 0
            return MaMe()
        else: return CoGaMd()
        

def InFo():
    print('==' * 10)
    print('''[정보 열람]
[개발 예정]''')
    rtn = input('Enter를 눌러 메인 메뉴로 돌아가기: ')
    MaMe()

def MaMe():
    print('==' * 10)
    print('[메인메뉴]')
    print('Grace Game alpha-test ver.0')
    print('Enter를 눌러 게임모드 선택 | 1번을 입력하여 정보 열람')
    strt = input('입력: ')
    if strt == '1':
        return InFo()
    else :
        return CoGaMd()
    
MaMe()

pygame.init()
Wid_W = 1600
Wid_H = 800
pygame.display.set_caption('GraceGame_a-tv.3')

#         R    G    B
Wte    = (255, 255, 255)
Ppl    = (255,   0, 225)
Grn    = (102, 204,   0)
Ylw    = (255, 255,   0)
Lbl    = (170, 190, 255)
Blu    = (  0,   0, 255)
Red    = (255,   0,   0)
Scl    = (255,  64,  48)
Blc    = (  0,   0,   0)
Brw    = ( 85,  65,   0)

Dsp = pygame.display.set_mode((Wid_W, Wid_H))
Dsp.fill(Blc)
x = int(Wid_W / 2)
y = int(Wid_H / 2)

clock = pygame.time.Clock()
FPS = 120
start_time = pygame.time.get_ticks()

loading_duration = 1500
loading_wait = 2000
bg_intro_start = loading_wait
bg_intro_end = bg_intro_start + 2000
title_fade_start = bg_intro_end
title_fade_duration = 500
font_loading = pygame.font.SysFont(None, 80)
font_title = pygame.font.SysFont(None, 120)
font_subtitle = pygame.font.SysFont(None, 100)

Modes = [
    ("Grace Mode", Grn),
    ("Fury Mode", Scl),
    ("Reflection Mode", Ppl)
]
mode_text, mode_color = Modes[StedMode]

pygame.init()
pygame.mixer.init()
OST1 = 'F:\코딩\C_MyWorks\Sz_GG\GG_a-t.v\GG_Sounds\OST1_GraceMode.mp3'
OST2 = 'F:\코딩\C_MyWorks\Sz_GG\GG_a-t.v\GG_Sounds\OST2_FuryMode.mp3'
OST3 = 'F:\코딩\C_MyWorks\Sz_GG\GG_a-t.v\GG_Sounds\OST1_GraceMode.mp3'
OSTs = [OST1, OST2, OST3]
CrtOst = OSTs[StedMode]
pygame.mixer.music.load(CrtOst)
pygame.mixer.music.play(-1)
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
    current_time = pygame.time.get_ticks()
    elapsed = current_time - start_time

    if elapsed < loading_wait:
        Dsp.fill(Wte)
        text = font_loading.render("Loading . . .", True, Blc)
        text_rect = text.get_rect(center=(Wid_W//2, Wid_H//2 - 40))
        Dsp.blit(text, text_rect)
        bar_width = 400
        bar_height = 20
        bar_x = Wid_W//2 - bar_width//2
        bar_y = Wid_H//2 + 20
        pygame.draw.rect(Dsp, Blc, (bar_x, bar_y, bar_width, bar_height), 2)
        
        if elapsed < loading_duration:
            progress = elapsed / loading_duration
        else:
            progress = 1
        fill_width = int(bar_width * progress)
        pygame.draw.rect(
            Dsp,
            Blc,
            (bar_x, bar_y, fill_width, bar_height)
        )

    elif elapsed < bg_intro_end:
        progress = (elapsed - bg_intro_start) / 2000
        rect_size = int(progress * max(Wid_W, Wid_H) * 2)
        rect = pygame.Rect(0, 0, rect_size, rect_size)
        rect.center = (Wid_W // 2, Wid_H // 2)
        pygame.draw.rect(Dsp, Blc, rect)
        
    elif elapsed < title_fade_start + title_fade_duration:
        Dsp.fill(Blc)
        progress = (elapsed - title_fade_start) / title_fade_duration
        alpha = int(255 * progress)
        text = font_title.render("GraceGame", True, Wte)
        subtext = font_subtitle.render(mode_text, True, mode_color)
        text.set_alpha(alpha)
        subtext.set_alpha(alpha)
        rect = text.get_rect(center=(Wid_W//2, Wid_H//2 - 60))
        subrect = text.get_rect(center=(Wid_W//2, (Wid_H//2)+60))
        Dsp.blit(text, rect)
        Dsp.blit(subtext, subrect)

    else:
        Dsp.fill(Blc)
        text = font_title.render("GraceGame", True, Wte)
        subtext = font_subtitle.render(mode_text, True, mode_color)
        rect = text.get_rect(center=(Wid_W//2, Wid_H//2 - 60))
        subrect = text.get_rect(center=(Wid_W//2, (Wid_H//2)+60))
        Dsp.blit(text, rect)
        Dsp.blit(subtext, subrect)
        
    pygame.display.flip()
    clock.tick(FPS)
pygame.quit()
sys.exit()

#font = pygame.font.SysFont(None, 72)
#text = font.render("Text", True, Wte)
#text_rect = text.get_rect(center=(x, y))
#Dsp.blit(text, text_rect)
