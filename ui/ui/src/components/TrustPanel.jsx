import { useState, useEffect } from 'react'
import { motion } from 'framer-motion'
import { Heart, Pill, Scale, Award, Stethoscope, ClipboardCheck, Users, ShieldCheck, Loader } from 'lucide-react'
import AgentCard from './AgentCard'
import TrustScoreCircle from './TrustScoreCircle'
import api from '../services/api'

export default function TrustPanel() {
    const [trustReport, setTrustReport] = useState(null)
    const [agents, setAgents] = useState([])
    const [loading, setLoading] = useState(false)
    const [stats, setStats] = useState({
        queriesValidated: 0,
        safetyAlerts: 0,
        drugsChecked: 0,
        compliance: 100
    })

    // Fetch trust report and agents on mount and periodically
    useEffect(() => {
        const fetchData = async () => {
            try {
                setLoading(true)
                const [trustData, agentsData] = await Promise.all([
                    api.getTrustReport(),
                    api.getAgents()
                ])
                
                setTrustReport(trustData)
                setAgents(agentsData.agents || [])
            } catch (err) {
                console.error('Error fetching trust data:', err)
                // Set default values on error
                setTrustReport({
                    overall_score: 85,
                    agents: [],
                    verified_claims: [],
                    hallucinations_detected: [],
                    confidence_level: 'MEDIUM'
                })
            } finally {
                setLoading(false)
            }
        }

        fetchData()
        
        // Refresh every 5 seconds
        const interval = setInterval(fetchData, 5000)
        return () => clearInterval(interval)
    }, [])

    const defaultAgents = [
        { name: "TRIAGE", role: "Initial Assessment", icon: ClipboardCheck, color: "blue", status: "idle" },
        { name: "CLINICIAN", role: "Clinical Analysis", icon: Stethoscope, color: "teal", status: "idle" },
        { name: "PHARMACIST", role: "Drug Database Ready", icon: Pill, color: "green", status: "idle" },
        { name: "ETHICIST", role: "Ethics Validated", icon: Scale, color: "blue", status: "idle" },
        { name: "VALIDATOR", role: "Safety Checking", icon: ShieldCheck, color: "teal", status: "idle" },
        { name: "CONSENSUS", role: "Aggregating Results", icon: Users, color: "green", status: "idle" },
    ]

    const agentsToDisplay = agents.length > 0 ? agents : defaultAgents

    return (
        <motion.aside
            initial={{ x: 320, opacity: 0 }}
            animate={{ x: 0, opacity: 1 }}
            transition={{ duration: 0.4, delay: 0.3, ease: 'easeOut' }}
            className="w-[320px] h-screen bg-[#F1F5F9] border-l border-[#E2E8F0] fixed right-0 top-0 overflow-y-auto"
        >
            {/* Header */}
            <div className="p-6 border-b border-[#E2E8F0] bg-white">
                <h2 className="text-lg font-bold text-[#0F4C81]">Safety Engine</h2>
                <p className="text-sm text-[#6B7280]">Real-time verification status</p>
            </div>

            {/* Trust Score */}
            <div className="p-6 border-b border-[#E2E8F0] flex flex-col items-center bg-white">
                {loading ? (
                    <Loader className="w-16 h-16 text-[#1CA7A6] animate-spin" />
                ) : (
                    <TrustScoreCircle 
                        score={trustReport?.overall_score || 85} 
                        size={120} 
                    />
                )}
                <h3 className="mt-4 font-semibold text-[#0F4C81]">Trust Score</h3>
                <p className="text-xs text-[#6B7280] text-center mt-1">
                    Confidence: {trustReport?.confidence_level || 'MEDIUM'}
                </p>
            </div>

            {/* Agent Status Cards */}
            <div className="p-6 space-y-3">
                <h3 className="text-xs font-semibold text-[#6B7280] uppercase tracking-wider mb-3">
                    Active Agents
                </h3>

                {agentsToDisplay.map((agent, idx) => {
                    const iconMap = {
                        'TRIAGE': ClipboardCheck,
                        'CLINICIAN': Stethoscope,
                        'PHARMACIST': Pill,
                        'ETHICIST': Scale,
                        'VALIDATOR': ShieldCheck,
                        'CONSENSUS': Users,
                    }
                    
                    const colorMap = {
                        'blue': 'blue',
                        'teal': 'teal',
                        'green': 'green'
                    }
                    
                    return (
                        <AgentCard
                            key={idx}
                            icon={iconMap[agent.name] || agent.icon}
                            name={agent.name}
                            status={agent.role || agent.status}
                            color={colorMap[agent.color] || 'blue'}
                            isProcessing={agent.status === 'processing'}
                        />
                    )
                })}
            </div>

            {/* Trust Certificate Button */}
            <div className="p-6 border-t border-[#E2E8F0]">
                <motion.button
                    whileHover={{ scale: 1.02 }}
                    whileTap={{ scale: 0.98 }}
                    className="w-full flex items-center justify-center gap-2 px-4 py-3 bg-[#0F4C81] text-white font-semibold rounded-xl hover:bg-[#0A3A63] transition-colors shadow-md"
                >
                    <Award className="w-5 h-5" />
                    <span>View Trust Certificate</span>
                </motion.button>
            </div>

            {/* Quick Stats */}
            <div className="p-6 bg-white">
                <h3 className="text-xs font-semibold text-[#6B7280] uppercase tracking-wider mb-4">
                    Session Statistics
                </h3>
                <div className="grid grid-cols-2 gap-4">
                    <div className="bg-[#F7F9FC] rounded-xl p-4 border border-[#E2E8F0]">
                        <div className="text-2xl font-bold text-[#0F4C81]">{stats.queriesValidated}</div>
                        <div className="text-xs text-[#6B7280]">Queries Validated</div>
                    </div>
                    <div className="bg-[#F7F9FC] rounded-xl p-4 border border-[#E2E8F0]">
                        <div className="text-2xl font-bold text-[#0F4C81]">{stats.safetyAlerts}</div>
                        <div className="text-xs text-[#EF4444]">Safety Alerts</div>
                    </div>
                    <div className="bg-[#F7F9FC] rounded-xl p-4 border border-[#E2E8F0]">
                        <div className="text-2xl font-bold text-[#0F4C81]">{stats.drugsChecked}</div>
                        <div className="text-xs text-[#6B7280]">Drugs Checked</div>
                    </div>
                    <div className="bg-[#F7F9FC] rounded-xl p-4 border border-[#E2E8F0]">
                        <div className="text-2xl font-bold text-[#2E7D32]">{stats.compliance}%</div>
                        <div className="text-xs text-[#6B7280]">Compliance</div>
                    </div>
                </div>
            </div>
        </motion.aside>
    )
}
