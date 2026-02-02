import { useState } from 'react'
import { motion } from 'framer-motion'
import {
    Shield,
    Activity,
    MessageSquare,
    Pill,
    Settings,
    HelpCircle,
    Phone
} from 'lucide-react'

const navItems = [
    { icon: MessageSquare, label: 'Chat', active: true },
    { icon: Activity, label: 'Health Dashboard' },
    { icon: Pill, label: 'Medications' },
    { icon: Settings, label: 'Settings' },
    { icon: HelpCircle, label: 'Help & Support' },
]

const agents = [
    { name: 'TRIAGE', status: 'Monitoring', online: true },
    { name: 'CLINICIAN', status: 'Analyzing', online: true },
    { name: 'PHARMACIST', status: 'Ready', online: true },
    { name: 'ETHICIST', status: 'Validating', online: true },
    { name: 'VALIDATOR', status: 'Checking', online: true },
    { name: 'CONSENSUS', status: 'Aggregating', online: true },
]

export default function Sidebar() {
    const [activeNav, setActiveNav] = useState('Chat')

    return (
        <motion.aside
            initial={{ x: -280, opacity: 0 }}
            animate={{ x: 0, opacity: 1 }}
            transition={{ duration: 0.4, ease: 'easeOut' }}
            className="w-[280px] h-screen bg-[#F1F5F9] border-r border-[#E2E8F0] flex flex-col fixed left-0 top-0 z-50"
        >
            {/* Logo */}
            <div className="p-6 border-b border-[#E2E8F0] bg-white">
                <div className="flex items-center gap-3">
                    <div className="w-10 h-10 rounded-xl bg-gradient-to-br from-[#0F4C81] to-[#0A3A63] flex items-center justify-center shadow-lg">
                        <Shield className="w-5 h-5 text-white" />
                    </div>
                    <div>
                        <h1 className="text-lg font-bold text-[#0F4C81] tracking-tight">VERITAS-MED</h1>
                        <p className="text-xs text-[#6B7280]">Trusted Medical AI</p>
                    </div>
                </div>
            </div>

            {/* Navigation */}
            <nav className="flex-1 p-4 space-y-1 overflow-y-auto">
                {navItems.map((item) => (
                    <motion.button
                        key={item.label}
                        onClick={() => setActiveNav(item.label)}
                        whileHover={{ x: 4 }}
                        whileTap={{ scale: 0.98 }}
                        className={`w-full flex items-center gap-3 px-4 py-3 rounded-xl transition-all duration-200 ${activeNav === item.label
                            ? 'bg-[#0F4C81] text-white shadow-md'
                            : 'hover:bg-white text-[#1F2937]'
                            }`}
                    >
                        <item.icon
                            className={`w-5 h-5 ${activeNav === item.label ? 'text-white' : 'text-[#6B7280]'
                                }`}
                        />
                        <span className="text-sm font-medium">
                            {item.label}
                        </span>
                    </motion.button>
                ))}

                {/* Agent Status Section */}
                <div className="mt-8 pt-6 border-t border-[#E2E8F0]">
                    <h3 className="text-xs font-semibold text-[#6B7280] uppercase tracking-wider px-4 mb-3">
                        Safety Agents
                    </h3>
                    <div className="space-y-2">
                        {agents.map((agent) => (
                            <motion.div
                                key={agent.name}
                                initial={{ opacity: 0, y: 10 }}
                                animate={{ opacity: 1, y: 0 }}
                                className="px-4 py-2 flex items-center justify-between bg-white rounded-lg"
                            >
                                <div className="flex items-center gap-2">
                                    <span className={`status-dot ${agent.online ? 'online' : 'offline'}`} />
                                    <span className="text-sm font-medium text-[#1F2937]">{agent.name}</span>
                                </div>
                                <span className="text-xs text-[#6B7280]">{agent.status}</span>
                            </motion.div>
                        ))}
                    </div>
                </div>
            </nav>

            {/* Emergency SOS Button */}
            <div className="p-4 border-t border-[#E2E8F0] bg-white">
                <motion.button
                    whileHover={{ scale: 1.02 }}
                    whileTap={{ scale: 0.98 }}
                    className="w-full flex items-center justify-center gap-2 px-4 py-3 bg-[#FEE2E2] hover:bg-[#FECACA] text-[#EF4444] font-semibold rounded-xl transition-colors animate-pulse-glow"
                >
                    <Phone className="w-5 h-5" />
                    <span>Emergency SOS</span>
                </motion.button>
            </div>
        </motion.aside>
    )
}
