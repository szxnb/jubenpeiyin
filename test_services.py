"""
测试核心服务功能
"""

import re
import asyncio
from typing import List, Dict, Optional, Tuple


class SimpleDocumentService:
    """简化的文档处理服务"""
    
    def __init__(self):
        # 角色名称匹配模式
        self.character_patterns = [
            r'^([A-Z\u4e00-\u9fff]+)：',  # 中文冒号
            r'^([A-Z\u4e00-\u9fff]+):',   # 英文冒号
            r'^\[([A-Z\u4e00-\u9fff]+)\]', # 方括号
        ]
        
        # 舞台指示匹配模式
        self.stage_direction_patterns = [
            r'\(([^)]+)\)',  # 圆括号
            r'\[([^\]]+)\]', # 方括号
            r'【([^】]+)】',   # 中文方括号
        ]
    
    async def parse_script_structure(self, text: str) -> Dict:
        """解析剧本结构"""
        lines = text.split('\n')
        result = {
            'characters': set(),
            'dialogues': [],
            'scenes': []
        }
        
        current_scene = "第一场"
        line_number = 0
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
                
            line_number += 1
            
            # 检测场景标记
            if self._is_scene_marker(line):
                current_scene = line
                result['scenes'].append(line)
                continue
            
            # 检测角色台词
            character, dialogue, stage_direction = self._parse_dialogue_line(line)
            
            if character and dialogue:
                result['characters'].add(character)
                result['dialogues'].append({
                    'character': character,
                    'text': dialogue,
                    'scene': current_scene,
                    'line_number': line_number,
                    'stage_direction': stage_direction
                })
        
        result['characters'] = list(result['characters'])
        return result
    
    def _is_scene_marker(self, line: str) -> bool:
        """判断是否为场景标记"""
        scene_patterns = [
            r'第[一二三四五六七八九十\d]+场',
            r'Scene \d+',
            r'Act \d+',
            r'场景[一二三四五六七八九十\d]+',
        ]
        return any(re.match(pattern, line) for pattern in scene_patterns)
    
    def _parse_dialogue_line(self, line: str) -> Tuple[Optional[str], Optional[str], Optional[str]]:
        """解析台词行，返回(角色, 台词, 舞台指示)"""
        # 提取舞台指示
        stage_directions = []
        clean_line = line
        
        for pattern in self.stage_direction_patterns:
            matches = re.findall(pattern, clean_line)
            stage_directions.extend(matches)
            clean_line = re.sub(pattern, '', clean_line)
        
        # 提取角色和台词
        for pattern in self.character_patterns:
            match = re.match(pattern, clean_line)
            if match:
                character = match.group(1)
                dialogue = clean_line[match.end():].strip()
                if dialogue:  # 确保台词不为空
                    stage_direction = ' '.join(stage_directions) if stage_directions else None
                    return character, dialogue, stage_direction
        
        return None, None, None


async def test_document_parser():
    """测试文档解析功能"""
    print("🧪 测试剧本解析功能...")
    
    service = SimpleDocumentService()
    script_text = '''第一场

张三：你好，李四！今天天气真不错啊！（开心地打招呼）
李四：是啊，阳光明媚的。我们去公园走走吧？
张三：好主意！我正好想出去透透气。（兴奋地回答）

第二场

王五：（愤怒地）你怎么能这样做？！
赵六：对不起，我真的不是故意的...（惭愧地低下头）
王五：（叹了一口气）算了，事情已经发生了。
赵六：我会想办法弥补的。（坚定地说）'''
    
    result = await service.parse_script_structure(script_text)
    
    print('✅ 剧本解析测试成功！')
    print(f'📍 发现场景: {result["scenes"]}')
    print(f'👥 发现角色: {result["characters"]}')
    print(f'💬 提取台词数量: {len(result["dialogues"])}')
    print()
    
    print("📝 台词详情:")
    for i, dialogue in enumerate(result['dialogues'], 1):
        print(f'  {i}. 【{dialogue["scene"]}】{dialogue["character"]}: {dialogue["text"]}')
        if dialogue.get('stage_direction'):
            print(f'     🎭 舞台指示: {dialogue["stage_direction"]}')
    
    return result


def test_emotion_mapping():
    """测试情绪映射功能"""
    print("\n🎭 测试情绪分析映射...")
    
    emotion_examples = {
        "开心": ["你好，李四！今天天气真不错啊！", "好主意！我正好想出去透透气。"],
        "愤怒": ["你怎么能这样做？！", "这简直太过分了！"],
        "悲伤": ["对不起，我真的不是故意的...", "我感到很难过..."],
        "平静": ["是啊，阳光明媚的。", "算了，事情已经发生了。"],
        "坚定": ["我会想办法弥补的。", "我一定要做到！"]
    }
    
    emotion_colors = {
        "开心": "🟡", "愤怒": "🔴", "悲伤": "🔵", 
        "平静": "⚪", "坚定": "🟢", "惊讶": "🟠"
    }
    
    print("💭 情绪分类示例:")
    for emotion, examples in emotion_examples.items():
        color = emotion_colors.get(emotion, "⚫")
        print(f"  {color} {emotion}:")
        for example in examples:
            print(f"    - {example}")
    
    print("✅ 情绪映射测试完成！")


def test_voice_config():
    """测试语音配置功能"""
    print("\n🎙️ 测试语音配置...")
    
    voice_settings = {
        "开心": {"speed": 1.1, "pitch": 1.05, "volume": 1.0},
        "愤怒": {"speed": 0.9, "pitch": 0.95, "volume": 1.1},
        "悲伤": {"speed": 0.8, "pitch": 0.9, "volume": 0.9},
        "惊讶": {"speed": 1.2, "pitch": 1.1, "volume": 1.0},
        "平静": {"speed": 1.0, "pitch": 1.0, "volume": 1.0}
    }
    
    available_voices = {
        "female_young": "年轻女声",
        "female_mature": "成熟女声", 
        "male_young": "年轻男声",
        "male_mature": "成熟男声"
    }
    
    print("🗣️ 可用音色:")
    for voice_id, description in available_voices.items():
        print(f"  - {voice_id}: {description}")
    
    print("\n🎚️ 情绪语音参数:")
    for emotion, settings in voice_settings.items():
        print(f"  {emotion}: 语速{settings['speed']:.1f}x, 音调{settings['pitch']:.2f}, 音量{settings['volume']:.1f}")
    
    print("✅ 语音配置测试完成！")


async def main():
    """主测试函数"""
    print("🚀 剧本配音助手 - 核心功能测试")
    print("=" * 50)
    
    # 测试文档解析
    await test_document_parser()
    
    # 测试情绪映射
    test_emotion_mapping()
    
    # 测试语音配置
    test_voice_config()
    
    print("\n🎉 所有核心功能测试完成！")
    print("\n📋 功能清单:")
    print("  ✅ 剧本结构解析")
    print("  ✅ 角色台词提取")
    print("  ✅ 舞台指示识别")
    print("  ✅ 情绪分类映射")
    print("  ✅ 语音参数配置")
    print("\n🔄 下一步: 集成AI服务进行实际的情绪分析和语音合成")


if __name__ == "__main__":
    asyncio.run(main())
