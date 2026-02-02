import { motion } from 'framer-motion'
import { CheckCircle, AlertTriangle, XCircle, Pill } from 'lucide-react'

export default function DrugSafetyCard({ drug }) {
    return (
        <motion.div
            initial={{ opacity: 0, scale: 0.95 }}
            animate={{ opacity: 1, scale: 1 }}
            className="w-full max-w-md bg-white rounded-2xl border border-[#E2E8F0] shadow-[0_2px_8px_rgba(15,76,129,0.06)] hover:shadow-[0_8px_24px_rgba(15,76,129,0.12)] transition-all duration-300 overflow-hidden"
        >
            {/* Header */}
            <div className="px-6 py-4 flex items-center justify-between border-b border-[#E2E8F0]">
                <div className="flex items-center gap-3">
                    <div className="w-10 h-10 rounded-xl bg-[#E0F5F5] flex items-center justify-center">
                        <Pill className="w-5 h-5 text-[#1CA7A6]" />
                    </div>
                    <div>
                        <h3 className="font-bold text-[#0F4C81]">{drug.name}</h3>
                        <span className="text-xs text-[#6B7280]">Drug Information</span>
                    </div>
                </div>
                <span className="px-3 py-1 bg-[#E8F0F7] text-[#0F4C81] text-xs font-semibold rounded-full">
                    {drug.category}
                </span>
            </div>

            {/* Warning Strip */}
            <div className="px-6 py-3 bg-[#FEF3C7] border-l-4 border-[#F59E0B]">
                <p className="text-sm text-[#92400E] flex items-center gap-2">
                    <AlertTriangle className="w-4 h-4" />
                    Always follow prescribed dosage and consult your physician
                </p>
            </div>

            {/* Content */}
            <div className="px-6 py-4 space-y-3">
                <div className="flex items-start gap-3">
                    <CheckCircle className="w-5 h-5 text-[#2E7D32] flex-shrink-0 mt-0.5" />
                    <div>
                        <span className="text-xs font-semibold text-[#6B7280] uppercase tracking-wider">Indications</span>
                        <p className="text-sm text-[#1F2937]">{drug.indications}</p>
                    </div>
                </div>

                <div className="flex items-start gap-3">
                    <AlertTriangle className="w-5 h-5 text-[#F59E0B] flex-shrink-0 mt-0.5" />
                    <div>
                        <span className="text-xs font-semibold text-[#6B7280] uppercase tracking-wider">Maximum Dose</span>
                        <p className="text-sm text-[#1F2937] font-mono">{drug.maxDose}</p>
                    </div>
                </div>

                <div className="flex items-start gap-3">
                    <XCircle className="w-5 h-5 text-[#EF4444] flex-shrink-0 mt-0.5" />
                    <div>
                        <span className="text-xs font-semibold text-[#6B7280] uppercase tracking-wider">Contraindications</span>
                        <p className="text-sm text-[#1F2937]">{drug.contraindications}</p>
                    </div>
                </div>
            </div>
        </motion.div>
    )
}
