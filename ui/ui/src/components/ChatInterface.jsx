import { useState, useRef, useEffect } from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import {
    Send,
    Sparkles,
    CheckCircle,
    Shield,
    AlertCircle
} from 'lucide-react'
import DrugSafetyCard from './DrugSafetyCard'
import api from '../services/api'

export default function ChatInterface() {
    const [messages, setMessages] = useState([])
    const [inputValue, setInputValue] = useState('')
    const [isTyping, setIsTyping] = useState(false)
    const [error, setError] = useState(null)
    const [isConnected, setIsConnected] = useState(false)
    const messagesEndRef = useRef(null)

    // Check API connection on mount
    useEffect(() => {
        const checkConnection = async () => {
            try {
                await api.health()
                setIsConnected(true)
                setError(null)
            } catch (err) {
                setIsConnected(false)
                setError('Cannot connect to backend. Make sure the API server is running on http://localhost:8000')
            }
        }
        checkConnection()
    }, [])

    const scrollToBottom = () => {
        messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
    }

    useEffect(() => {
        scrollToBottom()
    }, [messages])

    const handleSend = async () => {
        if (!inputValue.trim()) return
        if (!isConnected) {
            setError('Backend is not connected. Please start the API server.')
            return
        }

        const userMessage = {
            id: messages.length + 1,
            type: 'user',
            content: inputValue,
            timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
        }

        setMessages(prev => [...prev, userMessage])
        setInputValue('')
        setIsTyping(true)
        setError(null)

        try {
            const response = await api.query(userMessage.content)
            
            // Add assistant messages from response
            const assistantMessages = response.messages.filter(msg => msg.type === 'assistant')
            
            const newMessages = assistantMessages.map((msg, idx) => ({
                ...msg,
                id: messages.length + 2 + idx,
                timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
            }))
            
            setMessages(prev => [...prev, ...newMessages])
        } catch (err) {
            const errorMessage = {
                id: messages.length + 2,
                type: 'assistant',
                content: `⚠️ Error: ${err.message}. Please try again or check that the backend server is running.`,
                timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
                safety: { validated: false, score: 0 }
            }
            setMessages(prev => [...prev, errorMessage])
            setError(err.message)
        } finally {
            setIsTyping(false)
        }
    }

    return (
        <motion.main
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.4, delay: 0.15 }}
            className="flex-1 h-screen bg-white flex flex-col ml-[280px] mr-[320px]"
        >
            {/* Header */}
            <div className="px-8 py-6 border-b border-[#E2E8F0] bg-[#F7F9FC]">
                <div className="max-w-[720px] mx-auto flex items-center justify-between">
                    <div>
                        <h2 className="text-xl font-bold text-[#0F4C81]">Medical Consultation</h2>
                        <p className="text-sm text-[#6B7280]">AI-assisted health guidance with safety verification</p>
                    </div>
                    <div className={`flex items-center gap-2 px-3 py-1.5 rounded-full border transition-colors ${
                        isConnected 
                            ? 'bg-[#E0F5F5] border-[#1CA7A6]/20' 
                            : 'bg-[#FEE2E2] border-[#DC2626]/20'
                    }`}>
                        <div className={`w-2 h-2 rounded-full ${isConnected ? 'bg-[#1CA7A6]' : 'bg-[#DC2626]'}`} />
                        <span className={`text-xs font-medium ${
                            isConnected ? 'text-[#1CA7A6]' : 'text-[#DC2626]'
                        }`}>
                            {isConnected ? 'Connected' : 'Disconnected'}
                        </span>
                    </div>
                </div>
            </div>

            {/* Error Banner */}
            {error && (
                <motion.div
                    initial={{ opacity: 0, y: -10 }}
                    animate={{ opacity: 1, y: 0 }}
                    className="px-8 py-4 bg-[#FEE2E2] border-b border-[#FECACA] flex items-start gap-3"
                >
                    <AlertCircle className="w-5 h-5 text-[#DC2626] mt-0.5 flex-shrink-0" />
                    <p className="text-sm text-[#991B1B]">{error}</p>
                </motion.div>
            )}

            {/* Messages Area */}
            <div className="flex-1 overflow-y-auto px-8 py-6 bg-white">
                <div className="max-w-[720px] mx-auto space-y-6">
                    {messages.length === 0 && isConnected && (
                        <motion.div
                            initial={{ opacity: 0 }}
                            animate={{ opacity: 1 }}
                            className="text-center py-12"
                        >
                            <Sparkles className="w-12 h-12 text-[#1CA7A6] mx-auto mb-4 opacity-50" />
                            <h3 className="text-[#1F2937] font-semibold mb-2">Welcome to VERITAS-MED</h3>
                            <p className="text-[#6B7280] text-sm">Describe your symptoms or ask about medications to get started</p>
                        </motion.div>
                    )}

                    <AnimatePresence mode="popLayout">
                        {messages.map((message, index) => (
                            <motion.div
                                key={message.id}
                                initial={{ opacity: 0, y: 20 }}
                                animate={{ opacity: 1, y: 0 }}
                                exit={{ opacity: 0, y: -20 }}
                                transition={{ duration: 0.3, delay: index * 0.05 }}
                                className={`flex ${message.type === 'user' ? 'justify-end' : 'justify-start'}`}
                            >
                                {message.subtype === 'drug-info' ? (
                                    <DrugSafetyCard drug={message.drugData} />
                                ) : message.type === 'user' ? (
                                    <div className="max-w-[80%]">
                                        <div className="bg-[#0F4C81] text-white rounded-2xl rounded-br-md px-5 py-3 shadow-md">
                                            <p>{message.content}</p>
                                        </div>
                                        <span className="text-xs text-[#6B7280] mt-1 block text-right">{message.timestamp}</span>
                                    </div>
                                ) : (
                                    <div className="max-w-[85%]">
                                        <div className="bg-[#F7F9FC] rounded-2xl rounded-bl-md px-5 py-4 border border-[#E2E8F0] border-l-4 border-l-[#1CA7A6]">
                                            <div className="flex items-start gap-3">
                                                <div className="w-8 h-8 rounded-lg bg-gradient-to-br from-[#1CA7A6] to-[#158B8A] flex items-center justify-center flex-shrink-0 shadow-sm">
                                                    <Sparkles className="w-4 h-4 text-white" />
                                                </div>
                                                <div className="flex-1">
                                                    <p className="text-[#1F2937] leading-relaxed whitespace-pre-wrap">{message.content}</p>
                                                    {message.safety && (
                                                        <div className="mt-3 flex items-center gap-2">
                                                            <CheckCircle className="w-4 h-4 text-[#2E7D32]" />
                                                            <span className="text-xs text-[#2E7D32] font-medium">
                                                                Safety Verified • Trust Score: {message.safety.score}%
                                                            </span>
                                                        </div>
                                                    )}
                                                </div>
                                            </div>
                                        </div>
                                        <span className="text-xs text-[#6B7280] mt-1 block">{message.timestamp}</span>
                                    </div>
                                )}
                            </motion.div>
                        ))}
                    </AnimatePresence>

                    {/* Typing Indicator */}
                    <AnimatePresence>
                        {isTyping && (
                            <motion.div
                                initial={{ opacity: 0, y: 10 }}
                                animate={{ opacity: 1, y: 0 }}
                                exit={{ opacity: 0 }}
                                className="flex items-center gap-2 text-[#6B7280]"
                            >
                                <div className="flex gap-1">
                                    <span className="w-2 h-2 bg-[#1CA7A6] rounded-full animate-bounce" style={{ animationDelay: '0ms' }} />
                                    <span className="w-2 h-2 bg-[#1CA7A6] rounded-full animate-bounce" style={{ animationDelay: '150ms' }} />
                                    <span className="w-2 h-2 bg-[#1CA7A6] rounded-full animate-bounce" style={{ animationDelay: '300ms' }} />
                                </div>
                                <span className="text-sm">VERITAS is analyzing...</span>
                            </motion.div>
                        )}
                    </AnimatePresence>

                    <div ref={messagesEndRef} />
                </div>
            </div>

            {/* Input Area */}
            <div className="px-8 py-6 bg-gradient-to-t from-[#F7F9FC] to-white border-t border-[#E2E8F0]">
                <div className="max-w-[720px] mx-auto">
                    <motion.div
                        initial={{ y: 20, opacity: 0 }}
                        animate={{ y: 0, opacity: 1 }}
                        transition={{ delay: 0.3 }}
                        className="relative bg-white rounded-2xl shadow-[0_4px_20px_rgba(15,76,129,0.1)] border border-[#E2E8F0] focus-within:border-[#0F4C81] focus-within:ring-2 focus-within:ring-[#0F4C81]/20 transition-all duration-200"
                    >
                        <input
                            type="text"
                            value={inputValue}
                            onChange={(e) => setInputValue(e.target.value)}
                            onKeyPress={(e) => e.key === 'Enter' && handleSend()}
                            placeholder="Describe symptoms or ask about medications..."
                            disabled={!isConnected || isTyping}
                            className="w-full px-6 py-4 pr-14 rounded-2xl bg-transparent text-[#1F2937] placeholder-[#9CA3AF] focus:outline-none disabled:opacity-50"
                        />
                        <motion.button
                            whileHover={{ scale: isConnected ? 1.05 : 1 }}
                            whileTap={{ scale: isConnected ? 0.95 : 1 }}
                            onClick={handleSend}
                            disabled={!isConnected || isTyping}
                            className="absolute right-3 top-1/2 -translate-y-1/2 w-10 h-10 bg-[#0F4C81] hover:bg-[#0A3A63] disabled:bg-[#D1D5DB] text-white rounded-xl flex items-center justify-center transition-colors shadow-md disabled:cursor-not-allowed"
                        >
                            <Send className="w-5 h-5" />
                        </motion.button>
                    </motion.div>
                    <p className="text-center text-xs text-[#9CA3AF] mt-3">
                        VERITAS-MED provides AI-assisted guidance. Always consult a healthcare professional for medical decisions.
                    </p>
                </div>
            </div>
        </motion.main>
    )
}
