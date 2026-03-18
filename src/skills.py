"""
Darwin Skills System
技能系统 - 可扩展能力
"""

import os
import yaml

class Skill:
    def __init__(self, name, path):
        self.name = name
        self.path = path
        self.config = self.load_config()
    
    def load_config(self):
        config_path = os.path.join(self.path, "skill.yaml")
        if os.path.exists(config_path):
            with open(config_path, "r", encoding="utf-8") as f:
                return yaml.safe_load(f)
        return {}
    
    def get_description(self):
        return self.config.get("description", "")
    
    def get_prompts(self):
        return self.config.get("prompts", {})


class SkillManager:
    """技能管理器"""
    
    def __init__(self, skills_dir="skills"):
        self.skills_dir = skills_dir
        self.skills = {}
        self.load_all()
    
    def load_all(self):
        """加载所有技能"""
        if not os.path.exists(self.skills_dir):
            return
        
        for name in os.listdir(self.skills_dir):
            path = os.path.join(self.skills_dir, name)
            if os.path.isdir(path):
                self.skills[name] = Skill(name, path)
    
    def list_skills(self):
        """列出所有技能"""
        return {
            name: skill.get_description() 
            for name, skill in self.skills.items()
        }
    
    def get_skill(self, name):
        """获取技能"""
        return self.skills.get(name)


# 示例技能
EXAMPLE_SKILL = """
# skill.yaml
name: research
description: Autonomous research skill
prompts:
  system: "You are a research assistant."
  task: "Research the given topic and report findings."
"""

if __name__ == "__main__":
    manager = SkillManager()
    print("Available skills:", manager.list_skills())
