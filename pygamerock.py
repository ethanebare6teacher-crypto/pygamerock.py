import random
import pygame

class Button():
    def _init_(self ,x,y,pos,width,height):
      self.x = x
      self.y = y
      self.width = width
      self.height = height 
      self.pos = pos
    def clicked (self, pos):
      self.pos = pygame.mouse.get.pos
      if self.pos[0] > self.x + self.pos[0]<self.x + self.width:
        if self.pos[1] > self.y + self.pos[0]<self.y + self.height:
           return True
    return False
class RpsGame (): 
    def _init_(self):
        pygame.init()
        self.screen = pygame.display.set_mode((960,640))
        pygame.display.set_caption("RPS Smasher")
        self.bg = pygame.image.load("https://drive.google.com/drive/folders/1MugK2KMCw392UKynQNb52AwWMdGsz2i9?usp=sharing")
                        self.r_btn=
                        
pygame.image.load("https://drive.google.com/drive/folders/").convert_alpha()
                                 
pygame.image.load("p_button.png").convert_alpha()
self.s_btn=

pygame.image.load("s_button.png").convert_alpha()
self.choose_paper =   
         
pygame.image.load("paper.png").convert_alpha()         
       self.choose_scissors  =
       
pygame.image.load("scissors.png").convert_alpha()
       self.screen.blit(self.bg,(0,0))
       self.screen.blit(self.r_btn,(20,500))
       self.screen.blit(self.p_btn,(330,500))
       self.screen.blit(self.s_btn,(640,500))
       self.rock_btn= Button(20,500,(20,500),300.140)
       self.paper_btn= Button(330,500,(330,500),300,140)
       self.scissors_btn= Button(640,500(640,500),300,140)
       self.font=pygame.font.Font("comicsans",40)
       self.text= self.font.render(f"", True,(255,255,255))
       self.pl_score=0
       self.text = self.font.render(f" ", True, (255, 255, 255))
       
       self.pl_score = 0
       self.pc_score = 0
       
  def player(self):
      if self.rock_btn.clicked(30):
          self.p_option = "rock"
          self.screen.blit(self.choose_rock, (120, 200))
      elif self.paper_btn.clicked(340):
          self.p_option = "paper"
          self.screen.blit(self.choose_paper , (120, 200))
      else:
          self.scissors_btn.clicked(640)
          self.p_option = "scissors"
          self.screen.blit(self.choose_scissors, (120, 200))
          
      return self.p_option
    
  def computer(self):
      self.pc_random_choice = " "
      option = ["rock", "paper", "scissors"]
      pc_choice = random.choice(list(option))
      if pc_choice == "rock":
          self.pc_random_choice = "rock"
          pc_choice = self.choose_rock
      elif pc_choice == "paper":
          slef.pc_random_choice = "paper"
          pc_choice = self.choose_paper
      else:
          self.pc_random_choice = "scissors"
          pc_choice = self.choose_scissors
      pc_option = self.screen.blit(pc_choice, (600, 200))
      return pc_option
    
    def pl_score_cache(self):
      self.pl_score = 0
      self.pc_score = 0
      
      pl = self.p_option
      pc = self.pc_random_choice
      
      if pl == "rock" and pc == "paper" or pl == "paper" and pc == "scissors" or pl == "scissors" and pc == "rock":
           self.pc_score += 1
      elif pl == pc:
          pass
      else:
          self.pl_score += 1
          
      return self.pl_score
    
    def pc_score_cache(self):
      self.pl_score = 0
      self.pc_score = 0
      
      pl = self.p_option
      pc = self.pc_random_choice         