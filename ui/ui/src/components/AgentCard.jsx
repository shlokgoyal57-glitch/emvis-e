import { motion } from 'framer-motion'
import { HelpCircle } from 'lucide-react'

export default function AgentCard({ icon: Icon, name, status, color, isProcessing = false }) {
    const colorClasses = {
        red: {
            bg: 'bg-[#FEE2E2]',
            icon: 'text-[#EF4444]'
        },
        teal: {
            bg: 'bg-[#E0F5F5]',
            icon: 'text-[#1CA7A6]'
        },
        blue: {
            bg: 'bg-[#E8F0F7]',
            icon: 'text-[#0F4C81]'
        },
        green: {
            bg: 'bg-[#E8F5E9]',
            icon: 'text-[#2E7D32]'
        }
    }

    const colors = colorClasses[color] || colorClasses.blue
    const DisplayIcon = Icon || HelpCircle

    return (
        <motion.div
            whileHover={{ y: -2 }}
            className="bg-white rounded-2xl border border-[#E2E8F0] p-4 shadow-[0_2px_8px_rgba(15,76,129,0.06)] hover:shadow-[0_8px_24px_rgba(15,76,129,0.12)] transition-all duration-300"
        >
            <div className="flex items-center gap-3">
                <div className={`w-10 h-10 rounded-xl ${colors.bg} flex items-center justify-center ${isProcessing ? 'animate-pulse' : ''}`}>
                    <DisplayIcon className={`w-5 h-5 ${colors.icon}`} />
                </div>
                <div className="flex-1">
                    <h4 className="font-semibold text-[#1F2937] text-sm">{name}</h4>
                    <div className="flex items-center gap-2">
                        <span className={`status-dot ${isProcessing ? 'processing' : 'online'}`} />
                        <span className="text-xs text-[#6B7280]">{status}</span>
                    </div>
                </div>
            </div>

            {isProcessing && (
                <div className="mt-3 h-1 bg-[#F1F5F9] rounded-full overflow-hidden">
                    <motion.div
                        className="h-full bg-gradient-to-r from-[#1CA7A6] to-[#158B8A]"
                        initial={{ width: '0%' }}
                        animate={{ width: '100%' }}
                        transition={{ duration: 2, repeat: Infinity, ease: 'linear' }}
                    />
                </div>
            )}
        </motion.div>
    )
}
