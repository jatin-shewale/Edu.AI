"use client";

import Link from "next/link";
import { Button } from "@/components/ui/button";
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from "@/components/ui/card";
import {
  FileText,
  BookOpen,
  Brain,
  Target,
  Sparkles,
  MessageSquare,
  BarChart3,
  PenTool,
  Users,
  ArrowRight,
  Bot,
  Zap,
  Globe,
  Star,
  TrendingUp,
  Calendar,
  Award,
  ChevronRight,
} from "lucide-react";
import BackgroundBlur from "@/components/ui/background-blur";

export default function Dashboard() {
  const agents = [
    {
      title: "Writing Skills Evaluator",
      description:
        "Get detailed feedback on your Board Exam writing tasks (Articles, Letters, Debates) based on CBSE marking schemes.",
      icon: <FileText className="h-8 w-8 text-white" />,
      href: "/essay-evaluator",
      color: "from-violet-600 to-purple-600",
      features: [
        "Format & Content checks",
        "Grammar accuracy",
        "Expression scoring",
      ],
      status: "Ready",
    },
    {
      title: "Simulated Exam (NTA)",
      description:
        "Practice with personalized CUET-style MCQs and Board-level questions adapted to your NCERT syllabus.",
      icon: <BookOpen className="h-8 w-8 text-white" />,
      href: "/simulated-exam",
      color: "from-blue-600 to-indigo-600",
      features: ["NCERT-based MCQs", "Domain Subjects", "Time management"],
      status: "Ready",
    },
    {
      title: "Topic Generator",
      description:
        "Generate authentic writing prompts for English and Domain subjects with context for deep practice.",
      icon: <PenTool className="h-8 w-8 text-white" />,
      href: "/prompt-builder",
      color: "from-green-600 to-emerald-600",
      features: [
        "Current Affairs topics",
        "Case-study scenarios",
        "Board-style prompts",
      ],
      status: "Ready",
    },
    {
      title: "Conceptual Linker",
      description:
        "Challenge yourself with questions that connect concepts across chapters (e.g., Physics + Math), similar to JEE/CUET.",
      icon: <Target className="h-8 w-8 text-white" />,
      href: "/interdisciplinary-questions",
      color: "from-orange-600 to-red-600",
      features: [
        "Multi-concept problems",
        "Real-world application",
        "Critical thinking",
      ],
      status: "Ready",
    },
    {
      title: "Personal Mentor",
      description:
        "Get personalized study paths for Boards vs. Entrance Exams based on your weak areas.",
      icon: <Brain className="h-8 w-8 text-white" />,
      href: "/personal-tutor",
      color: "from-cyan-600 to-blue-700",
      features: [
        "Revision strategies",
        "Performance analysis",
        "Backlog management",
      ],
      status: "Ready",
    },
    {
      title: "Notes & Flashcards",
      description:
        "Create custom study materials, chapter summaries, and mnemonics tailored to your needs.",
      icon: <Sparkles className="h-8 w-8 text-white" />,
      href: "/content-generator",
      color: "from-pink-600 to-purple-700",
      features: [
        "One-shot summaries",
        "Formula sheets",
        "Visual concept maps",
      ],
      status: "Ready",
    },
    {
      title: "Answer Improver",
      description:
        "Improve your long-form answers for Boards with AI suggestions on keywords and structuring.",
      icon: <MessageSquare className="h-8 w-8 text-white" />,
      href: "/rephraser",
      color: "from-teal-600 to-cyan-600",
      features: [
        "Keyword optimization",
        "Formal tone adjustment",
        "Clarity enhancements",
      ],
      status: "Ready",
    },
    {
      title: "Progress Tracker",
      description:
        "Monitor your CUET & Board preparation journey with detailed analytics and percentile estimates.",
      icon: <BarChart3 className="h-8 w-8 text-white" />,
      href: "/progress-tracker",
      color: "from-indigo-600 to-purple-700",
      features: [
        "Mock test analytics",
        "Subject-wise strength",
        "Consistency tracking",
      ],
      status: "Ready",
    },
  ];

  return (
    <div className="min-h-screen bg-background relative overflow-hidden">
      <div className="mx-auto px-4 py-8 relative z-10">
        {/* Header Section */}
        <BackgroundBlur />
        <div className="text-center mb-12">
          <div className="inline-flex items-center justify-center px-4 py-2 mb-6 border border-white/10 rounded-full bg-white/5 backdrop-blur-sm">
            <Globe className="w-4 h-4 mr-2 text-blue-400" />
            <span className="text-sm font-medium text-white/80">
              Powered by Google's Agent Development Kit
            </span>
          </div>

          <h1 className="text-4xl md:text-6xl font-bold tracking-tighter mb-6 text-white">
            Your AI-Powered
            <br />
            <span className="gradient-text">Exam Dashboard</span>
          </h1>

          <p className="text-lg md:text-xl text-white/70 max-w-3xl mx-auto leading-relaxed mb-8">
            Access all 8 specialized AI agents designed to democratize quality
            CUET & Board preparation. Each agent works together to provide
            personalized, comprehensive learning support.
          </p>
        </div>

        {/* AI Agents Grid */}
        <div className="mb-12 px-12">
          <h2 className="text-2xl md:text-3xl font-bold text-white mb-8 text-center">
            Choose Your <span className="gradient-text">AI Agent</span>
          </h2>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
            {agents.map((agent, index) => (
              <Link key={index} href={agent.href}>
                <div className="group relative h-full">
                  <div
                    className={`absolute -inset-0.5 bg-gradient-to-r ${agent.color} opacity-20 group-hover:opacity-40 transition-opacity duration-300 rounded-2xl blur-sm`}
                  ></div>

                  <Card className="relative h-full bg-black/40 border-white/10 hover:border-white/20 transition-all duration-300 backdrop-blur-sm group-hover:transform group-hover:scale-105 cursor-pointer">
                    <CardHeader className="pb-4">
                      <div className="flex items-start justify-between">
                        <div
                          className={`w-14 h-14 rounded-xl bg-gradient-to-r ${agent.color} flex items-center justify-center shadow-lg mb-4`}
                        >
                          {agent.icon}
                        </div>
                        <div className="flex items-center gap-2">
                          <span className="text-xs px-2 py-1 bg-green-500/20 text-green-400 rounded-full border border-green-500/30">
                            {agent.status}
                          </span>
                          <ChevronRight className="w-4 h-4 text-white/40 group-hover:text-white/80 transition-colors" />
                        </div>
                      </div>

                      <CardTitle className="text-xl text-white font-semibold leading-tight">
                        {agent.title}
                      </CardTitle>
                    </CardHeader>

                    <CardContent className="space-y-4">
                      <CardDescription className="text-white/70 text-sm leading-relaxed">
                        {agent.description}
                      </CardDescription>

                      <div className="space-y-2">
                        <h4 className="text-white font-medium text-xs">
                          Key Features:
                        </h4>
                        <ul className="space-y-1">
                          {agent.features.map((feature, idx) => (
                            <li
                              key={idx}
                              className="flex items-center gap-2 text-white/60 text-xs"
                            >
                              <div className="w-1 h-1 rounded-full bg-gradient-to-r from-blue-400 to-purple-400"></div>
                              {feature}
                            </li>
                          ))}
                        </ul>
                      </div>

                      <div className="pt-2">
                        <Button
                          className="w-full bg-white/10 hover:bg-white/20 border-white/20 text-white group-hover:bg-white/30 transition-all duration-300"
                          variant="outline"
                        >
                          <Zap className="w-4 h-4 mr-2" />
                          Launch Agent
                        </Button>
                      </div>
                    </CardContent>
                  </Card>
                </div>
              </Link>
            ))}
          </div>
        </div>

        {/* Bottom CTA Section */}
        <div className="text-center">
          <div className="glass-card p-8 max-w-4xl mx-auto">
            <h3 className="text-2xl md:text-3xl font-bold text-white mb-4">
              🚀 Ready to Ace Your Exams?
            </h3>
            <p className="text-white/70 text-lg leading-relaxed mb-6">
              These AI agents work together to provide comprehensive,
              personalized education that adapts to your unique learning needs.
              Start with any agent and experience the future of democratized
              education in India.
            </p>

            <div className="flex flex-col sm:flex-row gap-4 justify-center">
              <Link href="/essay-evaluator">
                <Button className="button-primary px-8 py-4 text-lg flex items-center gap-3">
                  <Star className="w-5 h-5" />
                  Evaluate Writing Skills
                  <ArrowRight className="w-5 h-5" />
                </Button>
              </Link>
              <Link href="/personal-tutor">
                <Button className="button-secondary">
                  <Users className="w-5 h-5 mr-2" />
                  Get Personal Mentor
                </Button>
              </Link>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}