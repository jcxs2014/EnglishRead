#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, os, sys

BASE = "/Users/jcxs2014/Documents/Works/EnglishRead/notes/books/novels/beyond-the-edge-of-light-by-jamie-lowther-pinkerton"
OUT = "/Users/jcxs2014/Documents/Works/EnglishRead/.memory/raw-gates/beyond-the-edge-of-light-by-jamie-lowther-pinkerton/review"

chapters = {
 "ch43": {
   "source": "text/ch43_chapter_42.txt",
   "facts": [
     ("1100 时（9 月 2 日周一），Paget 与 Missie 驱车前往目的地，Paget 看地图说还有十分钟到；距 Shingle Street 那夜仅过了约三十六小时。",
      "Ten minutes and we’ll be there."),
     ("车驶入石门柱后沿混凝土道到检查站，牌子上写着 OFFICERS’ P.O.W. CAMP NO. 1, GRIZEDALE HALL，四周是高围栏与带刺铁丝网岗台。",
      "OFFICERS’ P.O.W. CAMP NO. 1, GRIZEDALE HALL"),
     ("迎接者是银发英国上校 Faulkner，系一战勋章、持手杖，直到彩窗光下 Missie 才看出他右腿是假腿。",
      "Faulkner’s right leg was prosthetic"),
     ("门房内挂着约二十件大衣（半打深蓝色，其余英军卡其色），架上一排军帽下各压着一张写有英军军衔与德国姓名的卡片。",
      "A score of overcoats hung on hangers from a rail"),
     ("Faulkner 用杖敲地说足球到了、周六比赛；Pohle 上尉笑着引用日内瓦公约称军官战俘不得被强迫劳动，战俘们哄笑。",
      "The football has arrived. The game is on for Saturday."),
     ("Paget 对 Durkheim 中尉陈述事实：他昨夜抵达，前天 0100 至 0800 之间在东海岸上空被击落，是机组唯一幸存者、一名空勤机枪手。",
      "some time between 0100 and 0800 hours yesterday morning"),
     ("Paget 指其可能是在空袭掩护下被空投的间谍、准备落地后换装接头；Durkheim 解领口掏出身份牌并拍打飞行徽章自证。",
      "Durkheim unbuttoned his collar and fumbled for his identity disc"),
     ("Durkheim 自报为 Staffel 3、Erprobungsgruppe 210 的 Leutnant，说自己飞的是单座战斗机 Me 109，不是 Dornier 的机枪手也不是间谍。",
      "I am Leutnant Durkheim of Staffel 3, Erprobungsgruppe 210"),
   ],
 },
 "ch44": {
   "source": "text/ch44_chapter_43.txt",
   "facts": [
     ("9 月 2 日周一傍晚，两人南行途中在 Ribblesdale 一间路边客栈歇脚，吃过早饭后各自上楼回房。",
      "THEY BROKE THE JOURNEY SOUTH AT A ROADSIDE INN IN RIBBLESDALE"),
     ("Missie 穿睡裙拖鞋，打算锁门关灯先睡，以免 Paget 重演在 Bull 发生的事；她低头道晚安侧身走过，他却没动。",
      "before Paget had thoughts of repeating what had occurred at the Bull"),
     ("Paget 两步跨过楼梯平台，抓住她手肘把她推进她的房间，命她坐下，又把她按坐到床上，她第一次真正感到害怕。",
      "Paget crossed the landing in a couple of strides and, gripping her elbow"),
     ("Missie 反击说没人问过她意愿：她走进 Miss Ormesby 的办公室，出来就成了 Third Officer Ormesby。",
      "I went into that bloody office Miss Ormesby and came out Third Officer Ormesby"),
     ("她质问是否意味着冷血杀害俘虏，Paget 沉默后瘫坐在床边，明确承认：不否认。",
      "No. I don’t deny it."),
     ("Paget 称没有选择，说千百万人会想求和以保住房舍妻儿，并说“目的证明手段正当”。",
      "the ends justify the means"),
     ("他临走警告说 Shingle Street 发生的一切永远不能外泄，任何人都不能知道。",
      "No one can ever know what happened at Shingle Street"),
     ("Missie 问 Durkheim 会怎样，Paget 答“没事，他不是我们要找的人”，随后开门离开。",
      "Nothing. He’s not our man."),
   ],
 },
 "ch45": {
   "source": "text/ch45_chapter_44.txt",
   "facts": [
     ("1200 时（9 月 3 日周二），Paget 前夜已说明今天要审的三人中有一人必须死，Missie 因此恨他，且命运握在她手里。",
      "ONE OF THE THREE MEN THEY WERE TO INTERROGATE TODAY WAS going to die"),
     ("地点是 Oldham 的 Glen Mill，现为二号战俘营（士兵营）；战前雇三千人，机房现摆六千张床，德意囚犯不足三分之一。",
      "Glen Mill employed three thousand people in Oldham"),
     ("Paget 装上遮光帘后开灯，Missie 与身边五英尺圆圈被黄光照亮，Paget 自己留在暗处。",
      "Missie and a five-foot circle around her were now bathed in yellow light"),
     ("首名受审者为战俘编号 two-zero-six-six 的 Flieger Hartmann，生于 1922 年 5 月 3 日，部队为 Kampfgeschwader Drei（轰炸机第三联队）。",
      "Two-zero-six-six. Third May twenty-two."),
     ("Missie 判断 Hartmann 比她矮两英寸、最多五英尺五，尸体旁的衣物他穿会太大，因此不是目标，她松了口气。",
      "He’s a couple of inches shorter than me – five-five at most"),
     ("Hartmann 供称自己是机首投弹手，飞机迫降沉海，飞行员尸体堵住出口，他在水下踢打挣扎。",
      "I was the bomb-aimer … in the nose"),
     ("Paget 给 Hartmann 搬椅并低声吩咐 Missie 继续说下去，他要更多眼泪；Missie 此刻恨他到极点。",
      "keep going. I want more tears."),
     ("Paget 追问救人的 unteroffizier 是 Bauer 还是 Mittelsten；Hartmann 察觉并说那人活着，随后不再回答。",
      "Which one? Bauer or Mittelsten? Ask him."),
   ],
 },
}

ok = True
for ch, spec in chapters.items():
    path = os.path.join(BASE, spec["source"])
    with open(path, encoding="utf-8") as f:
        t = f.read()
    facts = []
    for fact, anchor in spec["facts"]:
        n = t.count(anchor)
        i = t.find(anchor)
        if n != 1:
            print("ANCHOR PROBLEM", ch, n, repr(anchor)); ok = False; continue
        if not (20 <= len(anchor) <= 80):
            print("ANCHOR LEN", ch, len(anchor), repr(anchor)); ok = False
        facts.append({"fact": fact, "anchor": anchor, "start": i, "end": i + len(anchor)})
    out_dir = os.path.join(OUT, ch)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "1-suread.json"), "w", encoding="utf-8") as f:
        json.dump({"chapter": ch, "source": spec["source"], "facts": facts}, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(ch, "facts:", len(facts))

print("OK" if ok else "FAILED")
