'use client';

import { useState } from 'react';
import { motion } from 'framer-motion';

const MAIN_OPTIONS = [
  { id: 'study_abroad', name: '🎓 出国留学', description: '去海外深造，开阔国际视野' },
  { id: 'start_business', name: '💼 自主创业', description: '用100万启动自己的事业' },
  { id: 'invest', name: '📈 投资理财', description: '让钱生钱，实现财务自由' },
  { id: 'work', name: '🏢 进入职场', description: '找一份稳定的工作积累经验' },
  { id: 'buy_house', name: '🏠 买房定居', description: '在心仪的城市安家落户' },
  { id: 'gap_year', name: '✈️ 间隔年', description: '环游世界，寻找人生方向' },
];

const SUB_OPTIONS = {
  study_abroad: [
    { id: 'usa', name: '🇺🇸 美国', description: '顶尖教育资源，科技中心' },
    { id: 'uk', name: '🇬🇧 英国', description: '历史悠久，精英教育' },
    { id: 'canada', name: '🇨🇦 加拿大', description: '移民友好，生活舒适' },
    { id: 'australia', name: '🇦🇺 澳大利亚', description: '阳光海滩，多元文化' },
    { id: 'japan', name: '🇯🇵 日本', description: '东方文化，科技强国' },
    { id: 'germany', name: '🇩🇪 德国', description: '严谨治学，免费教育' },
  ],
  start_business: [
    { id: 'tech', name: '💻 科技互联网', description: '开发APP或网站，改变世界' },
    { id: 'cafe', name: '☕ 餐饮咖啡', description: '开一家有温度的小店' },
    { id: 'ecommerce', name: '🛒 电商贸易', description: '利用平台，线上卖货' },
    { id: 'content', name: '🎬 内容创作', description: '做UP主，打造个人IP' },
    { id: 'education', name: '📚 教育培训', description: '知识付费，帮助他人成长' },
    { id: 'service', name: '🔧 专业服务', description: '利用专业技能创业' },
  ],
  invest: [
    { id: 'stocks', name: '📊 股票基金', description: '追求高收益，承担高风险' },
    { id: 'real_estate', name: '🏘️ 房产投资', description: '购买小户型，稳健增值' },
    { id: 'startups', name: '🚀 天使投资', description: '投资初创公司，期待奇迹' },
    { id: 'bonds', name: '📜 稳健理财', description: '国债、定期，稳定收益' },
    { id: 'crypto', name: '₿ 加密货币', description: '高风险高回报的新领域' },
    { id: 'yourself', name: '🎯 投资自己', description: '学习技能，提升自我价值' },
  ],
  work: [
    { id: 'tech_company', name: '💻 互联网大厂', description: 'BAT、字节，高薪高压' },
    { id: 'finance', name: '🏦 金融机构', description: '银行、券商，光鲜亮丽' },
    { id: 'state_owned', name: '🏛️ 国企/考公', description: '稳定安逸，一眼望到头' },
    { id: 'startup', name: '🚀 创业公司', description: '高速成长，期权激励' },
    { id: 'foreign', name: '🌐 外企', description: 'work life balance，国际化' },
    { id: 'freelance', name: '💪 自由职业', description: '在家办公，自己当老板' },
  ],
  buy_house: [
    { id: 'beijing', name: '🏙️ 北京', description: '首都，机会最多但房价最贵' },
    { id: 'shanghai', name: '🌆 上海', description: '金融中心，国际化大都市' },
    { id: 'shenzhen', name: '🏢 深圳', description: '创业之都，年轻有活力' },
    { id: 'hangzhou', name: '🍃 杭州', description: '电商之都，宜居城市' },
    { id: 'chengdu', name: '🐼 成都', description: '天府之国，安逸巴适' },
    { id: 'hometown', name: '🏡 回老家', description: '陪伴家人，小确幸' },
  ],
  gap_year: [
    { id: 'travel', name: '🌍 环球旅行', description: '用脚步丈量世界' },
    { id: 'volunteer', name: '❤️ 公益支教', description: '去山区支教，帮助他人' },
    { id: 'learn_skill', name: '🎨 学习技能', description: '学画画、学音乐、学厨艺' },
    { id: 'write', name: '✍️ 写书创作', description: '把你的故事写下来' },
    { id: 'family', name: '👨‍👩‍👧 陪伴家人', description: '好好陪陪父母' },
    { id: 'explore', name: '🧭 探索自我', description: '尝试各种可能性' },
  ],
};

const PERSONALITY_OPTIONS = [
  { id: 'aggressive', name: '🔥 激进型', description: '爱冒险，追求高回报' },
  { id: 'balanced', name: '⚖️ 平衡型', description: '稳中求进，兼顾风险与收益' },
  { id: 'conservative', name: '🐢 保守型', description: '求安稳，不喜欢冒险' },
];

export default function Home() {
  const [step, setStep] = useState(1);
  const [mainChoice, setMainChoice] = useState(null);
  const [subChoice, setSubChoice] = useState(null);
  const [personality, setPersonality] = useState(null);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [showResult, setShowResult] = useState(false);
  const [activeBranch, setActiveBranch] = useState('best');
  const [loadingText, setLoadingText] = useState('🔮 正在推演未来...');

  const handleSimulate = async () => {
    if (!mainChoice || !subChoice || !personality) return;

    setLoading(true);
    setLoadingText('🔮 正在连接DeepSeek AI...');
    
    try {
      const response = await fetch('http://localhost:8020/api/simulate', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          username: '22岁毕业生',
          decision: {
            content: `${mainChoice.name} - ${subChoice.name}`,
            age: 22,
            city: subChoice.name,
            personality: personality.name,
            risk_preference: personality.id === 'aggressive' ? 80 : personality.id === 'balanced' ? 50 : 20,
            main_choice: mainChoice.id,
            sub_choice: subChoice.id
          }
        })
      });

      const data = await response.json();
      
      setLoadingText('🤖 AI正在为你创作15个独特的故事...');
      
      const timelineResponse = await fetch('http://localhost:8020/api/timeline/' + data.timeline_id);
      const timelineData = await timelineResponse.json();
      
      setResult(timelineData);
      setShowResult(true);
    } catch (error) {
      console.error('模拟失败:', error);
      alert('模拟失败，请稍后重试');
    } finally {
      setLoading(false);
    }
  };

  const getBranchName = (type) => {
    switch (type) {
      case 'normal': return '正常线';
      case 'worst': return '最坏线';
      case 'best': return '最佳线';
      default: return type;
    }
  };

  const getBranchColor = (type) => {
    switch (type) {
      case 'normal': return 'from-blue-400 to-blue-600';
      case 'worst': return 'from-red-400 to-red-600';
      case 'best': return 'from-green-400 to-green-600';
      default: return 'from-gray-400 to-gray-600';
    }
  };

  const getTimePointName = (tp) => {
    switch (tp) {
      case 'initial': return '初始状态';
      case '1m': return '1个月后';
      case '1y': return '1年后';
      case '3y': return '3年后';
      case '5y': return '5年后';
      case '10y': return '10年后';
      default: return tp;
    }
  };

  const reset = () => {
    setStep(1);
    setMainChoice(null);
    setSubChoice(null);
    setPersonality(null);
    setResult(null);
    setShowResult(false);
    setActiveBranch('best');
  };

  return (
    <main className="min-h-screen p-4 md:p-8">
      <div className="max-w-6xl mx-auto">
        <motion.div 
          initial={{ opacity: 0, y: -20 }}
          animate={{ opacity: 1, y: 0 }}
          className="text-center mb-8"
        >
          <h1 className="text-4xl md:text-5xl font-bold mb-4 bg-gradient-to-r from-yellow-400 via-orange-500 to-red-500 bg-clip-text text-transparent">
            💰 22岁 · 100万
          </h1>
          <p className="text-xl text-white/70">
            你的人生从这里开始...
          </p>
        </motion.div>

        {!showResult ? (
          <div className="space-y-6">
            {step === 1 && (
              <motion.div
                initial={{ opacity: 0, scale: 0.95 }}
                animate={{ opacity: 1, scale: 1 }}
                className="glass-card p-6 md:p-8"
              >
                <h2 className="text-2xl font-bold mb-6 text-center text-yellow-300">
                  🎯 你想用这100万做什么？
                </h2>
                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                  {MAIN_OPTIONS.map((option) => (
                    <motion.button
                      key={option.id}
                      whileHover={{ scale: 1.02 }}
                      whileTap={{ scale: 0.98 }}
                      onClick={() => {
                        setMainChoice(option);
                        setStep(2);
                      }}
                      className="p-6 bg-white/5 border-2 border-white/20 rounded-xl hover:border-yellow-500 transition text-left"
                    >
                      <div className="text-2xl mb-2">{option.name.split(' ')[0]}</div>
                      <div className="text-lg font-bold text-white mb-1">{option.name.split(' ').slice(1).join(' ')}</div>
                      <div className="text-sm text-white/60">{option.description}</div>
                    </motion.button>
                  ))}
                </div>
              </motion.div>
            )}

            {step === 2 && mainChoice && (
              <motion.div
                initial={{ opacity: 0, x: 20 }}
                animate={{ opacity: 1, x: 0 }}
                className="glass-card p-6 md:p-8"
              >
                <div className="flex items-center justify-between mb-6">
                  <h2 className="text-2xl font-bold text-yellow-300">
                    📍 具体选择
                  </h2>
                  <button
                    onClick={() => setStep(1)}
                    className="px-4 py-2 bg-white/10 rounded-lg hover:bg-white/20 transition"
                  >
                    ← 返回
                  </button>
                </div>
                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                  {SUB_OPTIONS[mainChoice.id]?.map((option) => (
                    <motion.button
                      key={option.id}
                      whileHover={{ scale: 1.02 }}
                      whileTap={{ scale: 0.98 }}
                      onClick={() => {
                        setSubChoice(option);
                        setStep(3);
                      }}
                      className="p-6 bg-white/5 border-2 border-white/20 rounded-xl hover:border-yellow-500 transition text-left"
                    >
                      <div className="text-2xl mb-2">{option.name.split(' ')[0]}</div>
                      <div className="text-lg font-bold text-white mb-1">{option.name.split(' ').slice(1).join(' ')}</div>
                      <div className="text-sm text-white/60">{option.description}</div>
                    </motion.button>
                  ))}
                </div>
              </motion.div>
            )}

            {step === 3 && subChoice && (
              <motion.div
                initial={{ opacity: 0, x: 20 }}
                animate={{ opacity: 1, x: 0 }}
                className="glass-card p-6 md:p-8"
              >
                <div className="flex items-center justify-between mb-6">
                  <h2 className="text-2xl font-bold text-yellow-300">
                    🧠 你的性格是？
                  </h2>
                  <button
                    onClick={() => setStep(2)}
                    className="px-4 py-2 bg-white/10 rounded-lg hover:bg-white/20 transition"
                  >
                    ← 返回
                  </button>
                </div>
                <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                  {PERSONALITY_OPTIONS.map((option) => (
                    <motion.button
                      key={option.id}
                      whileHover={{ scale: 1.02 }}
                      whileTap={{ scale: 0.98 }}
                      onClick={() => {
                        setPersonality(option);
                      }}
                      className={`p-6 border-2 rounded-xl transition text-left ${
                        personality?.id === option.id 
                          ? 'border-yellow-500 bg-yellow-500/10' 
                          : 'border-white/20 bg-white/5 hover:border-yellow-500'
                      }`}
                    >
                      <div className="text-2xl mb-2">{option.name.split(' ')[0]}</div>
                      <div className="text-lg font-bold text-white mb-1">{option.name.split(' ').slice(1).join(' ')}</div>
                      <div className="text-sm text-white/60">{option.description}</div>
                    </motion.button>
                  ))}
                </div>
                {personality && (
                  <motion.button
                    initial={{ opacity: 0, y: 20 }}
                    animate={{ opacity: 1, y: 0 }}
                    whileHover={{ scale: 1.02 }}
                    whileTap={{ scale: 0.98 }}
                    onClick={handleSimulate}
                    disabled={loading}
                    className="w-full mt-8 py-4 bg-gradient-to-r from-yellow-500 to-orange-600 text-white font-bold rounded-lg hover:from-yellow-600 hover:to-orange-700 transition disabled:opacity-50 disabled:cursor-not-allowed text-xl"
                  >
                    {loading ? loadingText : '✨ 开始你的人生！'}
                  </motion.button>
                )}
              </motion.div>
            )}
          </div>
        ) : (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            className="space-y-8"
          >
            {result && result.timeline && (
              <motion.div
                initial={{ opacity: 0, y: -20 }}
                animate={{ opacity: 1, y: 0 }}
                className="relative overflow-hidden rounded-3xl"
              >
                <div className="absolute inset-0 bg-gradient-to-br from-yellow-500/20 via-orange-500/10 to-red-500/20" />
                <div className="absolute inset-0 bg-gradient-to-t from-black/60 to-transparent" />
                <div className="relative p-8">
                  <div className="flex flex-col md:flex-row justify-between items-start md:items-center gap-4 mb-8">
                    <div>
                      <h2 className="text-3xl md:text-4xl font-bold bg-gradient-to-r from-yellow-300 via-orange-300 to-red-300 bg-clip-text text-transparent mb-2">
                        🌟 命运推演结果
                      </h2>
                      <p className="text-xl text-white/80 font-medium">
                        {mainChoice?.name} → {subChoice?.name}
                      </p>
                    </div>
                    <motion.button
                      whileHover={{ scale: 1.05 }}
                      whileTap={{ scale: 0.95 }}
                      onClick={reset}
                      className="px-6 py-3 bg-gradient-to-r from-purple-500 to-pink-500 text-white font-bold rounded-2xl hover:from-purple-600 hover:to-pink-600 transition-all shadow-lg shadow-purple-500/25"
                    >
                      🔄 重新选择
                    </motion.button>
                  </div>
                  
                  <div className="grid grid-cols-2 gap-6 mb-6">
                    <motion.div
                      initial={{ opacity: 0, x: -20 }}
                      animate={{ opacity: 1, x: 0 }}
                      transition={{ delay: 0.1 }}
                      className="relative overflow-hidden rounded-2xl bg-gradient-to-br from-green-500/20 to-emerald-500/10 border border-green-500/30 p-6"
                    >
                      <div className="absolute top-0 right-0 w-32 h-32 bg-green-500/20 rounded-full blur-3xl" />
                      <div className="relative">
                        <div className="text-green-300 text-sm font-medium uppercase tracking-wider mb-2">成功概率</div>
                        <div className="text-5xl font-bold text-white mb-2">
                          {result.timeline.success_probability}%
                        </div>
                        <div className="w-full bg-green-500/20 rounded-full h-3">
                          <motion.div
                            initial={{ width: 0 }}
                            animate={{ width: `${result.timeline.success_probability}%` }}
                            transition={{ delay: 0.5, duration: 1, ease: "easeOut" }}
                            className="bg-gradient-to-r from-green-400 to-emerald-500 h-3 rounded-full"
                          />
                        </div>
                      </div>
                    </motion.div>
                    
                    <motion.div
                      initial={{ opacity: 0, x: 20 }}
                      animate={{ opacity: 1, x: 0 }}
                      transition={{ delay: 0.2 }}
                      className="relative overflow-hidden rounded-2xl bg-gradient-to-br from-red-500/20 to-rose-500/10 border border-red-500/30 p-6"
                    >
                      <div className="absolute top-0 right-0 w-32 h-32 bg-red-500/20 rounded-full blur-3xl" />
                      <div className="relative">
                        <div className="text-red-300 text-sm font-medium uppercase tracking-wider mb-2">崩溃概率</div>
                        <div className="text-5xl font-bold text-white mb-2">
                          {result.timeline.collapse_probability}%
                        </div>
                        <div className="w-full bg-red-500/20 rounded-full h-3">
                          <motion.div
                            initial={{ width: 0 }}
                            animate={{ width: `${result.timeline.collapse_probability}%` }}
                            transition={{ delay: 0.6, duration: 1, ease: "easeOut" }}
                            className="bg-gradient-to-r from-red-400 to-rose-500 h-3 rounded-full"
                          />
                        </div>
                      </div>
                    </motion.div>
                  </div>
                  
                  {result.timeline.summary && (
                    <motion.div
                      initial={{ opacity: 0, y: 20 }}
                      animate={{ opacity: 1, y: 0 }}
                      transition={{ delay: 0.3 }}
                      className="bg-white/5 backdrop-blur-sm rounded-2xl border border-white/10 p-6"
                    >
                      <p className="text-lg md:text-xl text-white/90 leading-relaxed">
                        📖 {result.timeline.summary}
                      </p>
                    </motion.div>
                  )}
                </div>
              </motion.div>
            )}

            <div className="space-y-6">
              <div className="flex gap-2 bg-white/5 p-2 rounded-2xl">
                {[
                  { id: 'best', name: '🏆 最佳线', color: 'from-green-500 to-emerald-600', textColor: 'text-green-300' },
                  { id: 'normal', name: '🌱 平稳线', color: 'from-blue-500 to-cyan-600', textColor: 'text-blue-300' },
                  { id: 'worst', name: '💔 崩溃线', color: 'from-red-500 to-rose-600', textColor: 'text-red-300' }
                ].map((tab) => (
                  <motion.button
                    key={tab.id}
                    whileHover={{ scale: 1.02 }}
                    whileTap={{ scale: 0.98 }}
                    onClick={() => setActiveBranch(tab.id)}
                    className={`flex-1 py-4 px-6 rounded-xl font-bold text-lg transition-all ${
                      activeBranch === tab.id
                        ? `bg-gradient-to-r ${tab.color} text-white shadow-lg`
                        : 'bg-transparent text-white/50 hover:text-white/80'
                    }`}
                  >
                    {tab.name}
                  </motion.button>
                ))}
              </div>
              
              {['best', 'normal', 'worst'].map((branchType) => {
                if (branchType !== activeBranch) return null;
                
                const branchStates = result ? result.states.filter(s => s.branch_type === branchType) : [];
                const branchIcon = branchType === 'best' ? '🏆' : branchType === 'normal' ? '🌱' : '💔';
                const branchEmoji = branchType === 'best' ? '✨' : branchType === 'normal' ? '📝' : '⚠️';
                
                return (
                  <motion.div
                    key={branchType}
                    initial={{ opacity: 0, y: 20 }}
                    animate={{ opacity: 1, y: 0 }}
                    transition={{ duration: 0.3 }}
                    className="relative"
                  >
                    <div className={`relative overflow-hidden rounded-3xl ${
                      branchType === 'best' 
                        ? 'bg-gradient-to-br from-green-500/15 via-emerald-500/10 to-teal-500/15 border border-green-500/30' 
                        : branchType === 'normal'
                        ? 'bg-gradient-to-br from-blue-500/15 via-cyan-500/10 to-sky-500/15 border border-blue-500/30'
                        : 'bg-gradient-to-br from-red-500/15 via-rose-500/10 to-orange-500/15 border border-red-500/30'
                    }`}>
                      <div className={`absolute top-0 left-0 w-64 h-64 ${
                        branchType === 'best' ? 'bg-green-500/20' : 
                        branchType === 'normal' ? 'bg-blue-500/20' : 'bg-red-500/20'
                      } rounded-full blur-3xl -translate-x-1/2 -translate-y-1/2`} />
                      
                      <div className="relative p-6 md:p-8">
                        <div className="flex items-center gap-4 mb-8">
                          <div className={`w-16 h-16 rounded-2xl flex items-center justify-center text-3xl ${
                            branchType === 'best' 
                              ? 'bg-gradient-to-br from-green-500 to-emerald-600' 
                              : branchType === 'normal'
                              ? 'bg-gradient-to-br from-blue-500 to-cyan-600'
                              : 'bg-gradient-to-br from-red-500 to-rose-600'
                          } shadow-lg`}>
                            {branchIcon}
                          </div>
                          <div>
                            <h3 className={`text-2xl md:text-3xl font-bold ${
                              branchType === 'best' 
                                ? 'text-green-300' 
                                : branchType === 'normal'
                                ? 'text-blue-300'
                                : 'text-red-300'
                            }`}>
                              {branchEmoji} {getBranchName(branchType)}
                            </h3>
                            <p className="text-white/60 text-sm mt-1">
                              {branchType === 'best' ? '一帆风顺，人生赢家' : 
                               branchType === 'normal' ? '平平淡淡，真实人生' : '历经坎坷，逆风翻盘'}
                            </p>
                          </div>
                        </div>
                        
                        <div className="relative">
                          <div className={`absolute left-8 top-0 bottom-0 w-0.5 ${
                            branchType === 'best' ? 'bg-gradient-to-b from-green-500 to-emerald-500' :
                            branchType === 'normal' ? 'bg-gradient-to-b from-blue-500 to-cyan-500' :
                            'bg-gradient-to-b from-red-500 to-rose-500'
                          } opacity-30`} />
                          
                          <div className="space-y-6">
                            {branchStates
                              .sort((a, b) => {
                                const order = ['initial', '1m', '1y', '3y', '5y', '10y'];
                                return order.indexOf(a.time_point) - order.indexOf(b.time_point);
                              })
                              .map((state, stateIndex) => (
                                <motion.div
                                  key={state.id}
                                  initial={{ opacity: 0, x: -20 }}
                                  animate={{ opacity: 1, x: 0 }}
                                  transition={{ delay: stateIndex * 0.08 }}
                                  className="relative pl-16"
                                >
                                  <div className={`absolute left-5 w-6 h-6 rounded-full border-4 ${
                                    branchType === 'best' 
                                      ? 'bg-green-500 border-green-400' 
                                      : branchType === 'normal'
                                      ? 'bg-blue-500 border-blue-400'
                                      : 'bg-red-500 border-red-400'
                                  } shadow-lg z-10`} />
                                  
                                  <div className={`relative overflow-hidden rounded-2xl border ${
                                    branchType === 'best' 
                                      ? 'bg-white/5 border-green-500/20 hover:border-green-500/40' 
                                      : branchType === 'normal'
                                      ? 'bg-white/5 border-blue-500/20 hover:border-blue-500/40'
                                      : 'bg-white/5 border-red-500/20 hover:border-red-500/40'
                                  } transition-all duration-300 hover:shadow-xl`}>
                                    <div className="p-5 md:p-6">
                                      <div className="flex flex-wrap items-center justify-between gap-4 mb-4">
                                        <div className={`inline-flex items-center gap-2 px-4 py-2 rounded-full text-sm font-semibold ${
                                          branchType === 'best' 
                                            ? 'bg-green-500/20 text-green-300' 
                                            : branchType === 'normal'
                                            ? 'bg-blue-500/20 text-blue-300'
                                            : 'bg-red-500/20 text-red-300'
                                        }`}>
                                          🕐 {getTimePointName(state.time_point)}
                                        </div>
                                        
                                        {state.state_json && (
                                          <div className="flex flex-wrap gap-3">
                                            <div className="flex items-center gap-1.5">
                                              <span className="text-yellow-400">💵</span>
                                              <span className="text-yellow-300 font-bold text-sm">
                                                ¥{state.state_json.finance?.cash?.toLocaleString() || 'N/A'}
                                              </span>
                                            </div>
                                            {state.state_json.finance?.debt > 0 && (
                                              <div className="flex items-center gap-1.5">
                                                <span className="text-red-400">💳</span>
                                                <span className="text-red-300 font-bold text-sm">
                                                  债务: ¥{state.state_json.finance?.debt?.toLocaleString() || 'N/A'}
                                                </span>
                                              </div>
                                            )}
                                            <div className="flex items-center gap-1.5">
                                              <span className="text-purple-400">😰</span>
                                              <span className="text-purple-300 font-bold text-sm">
                                                {state.state_json.mental?.stress || 'N/A'}%
                                              </span>
                                            </div>
                                            <div className="flex items-center gap-1.5">
                                              <span className="text-emerald-400">😊</span>
                                              <span className="text-emerald-300 font-bold text-sm">
                                                {state.state_json.mental?.happiness || 'N/A'}%
                                              </span>
                                            </div>
                                          </div>
                                        )}
                                      </div>
                                      
                                      {state.narrative_text && (
                                        <p className="text-white/85 text-base leading-relaxed">
                                          {state.narrative_text}
                                        </p>
                                      )}
                                    </div>
                                  </div>
                                </motion.div>
                              ))}
                          </div>
                        </div>
                      </div>
                    </div>
                  </motion.div>
                );
              })}
            </div>
            
            <motion.div
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              transition={{ delay: 1.2 }}
              className="text-center py-8"
            >
              <p className="text-white/50 text-sm">
                💫 每一个选择，都是命运的分叉口
              </p>
            </motion.div>
          </motion.div>
        )}
      </div>
    </main>
  );
}
