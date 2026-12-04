"""مولّد تلقائياً — مكتبة py_consul لـ APL.

مكتبة consul للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية consul، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PY_CONSUL_FUNCS = {
    "كونسول_أساس_HTTP_كلينت": "consul.base.HTTPClient",
    "كونسول_أساس_HTTP_كلينت_أغلق": "consul.base.HTTPClient.close",
    "كونسول_أساس_HTTP_كلينت_احذف": "consul.base.HTTPClient.delete",
    "كونسول_أساس_HTTP_كلينت_بوت": "consul.base.HTTPClient.put",
    "كونسول_أساس_HTTP_كلينت_بوست": "consul.base.HTTPClient.post",
    "كونسول_أساس_HTTP_كلينت_جلب": "consul.base.HTTPClient.get",
    "كونسول_أساس_HTTP_كلينت_وري": "consul.base.HTTPClient.uri",
    "كونسول_أساس_ريسبونس": "consul.base.Response",
    "كونسول_أساس_كونسول": "consul.base.Consul",
    "كونسول_أساس_كونسول_بريبار_هيديرس": "consul.base.Consul.prepare_headers",
    "كونسول_أساس_كونسول_هتب_كونيكت": "consul.base.Consul.http_connect",
    "كونسول_ابي_إعداد_إعداد": "consul.api.config.Config",
    "كونسول_ابي_إعداد_إعداد_احذف": "consul.api.config.Config.delete",
    "كونسول_ابي_إعداد_إعداد_جلب": "consul.api.config.Config.get",
    "كونسول_ابي_إعداد_إعداد_ضبط": "consul.api.config.Config.set",
    "كونسول_ابي_إعداد_إعداد_قائمة": "consul.api.config.Config.list",
    "كونسول_ابي_إعداد_إعداد_ينتري": "consul.api.config.ConfigEntry",
    "كونسول_ابي_اجينت_اجينت": "consul.api.agent.Agent",
    "كونسول_ابي_اجينت_اجينت_اربط": "consul.api.agent.Agent.join",
    "كونسول_ابي_اجينت_اجينت_تشيكس": "consul.api.agent.Agent.checks",
    "كونسول_ابي_اجينت_اجينت_ريلود": "consul.api.agent.Agent.reload",
    "كونسول_ابي_اجينت_اجينت_سيرفيسيس": "consul.api.agent.Agent.services",
    "كونسول_ابي_اجينت_اجينت_سيرفيك_ديفينيتيون": "consul.api.agent.Agent.service_definition",
    "كونسول_ابي_اجينت_اجينت_سيلف": "consul.api.agent.Agent.self",
    "كونسول_ابي_اجينت_اجينت_فورك_ليف": "consul.api.agent.Agent.force_leave",
    "كونسول_ابي_اجينت_اجينت_ليف": "consul.api.agent.Agent.leave",
    "كونسول_ابي_اجينت_اجينت_مونيتور": "consul.api.agent.Agent.monitor",
    "كونسول_ابي_اجينت_اجينت_ميتريكس": "consul.api.agent.Agent.metrics",
    "كونسول_ابي_اجينت_اجينت_ميمبيرس": "consul.api.agent.Agent.members",
    "كونسول_ابي_اجينت_اجينت_مينتينانك": "consul.api.agent.Agent.maintenance",
    "كونسول_ابي_اكل_ACL": "consul.api.acl.ACL",
    "كونسول_ابي_اكل_ACL_بوتستراب": "consul.api.acl.ACL.bootstrap",
    "كونسول_ابي_اكل_ACL_لوجاوت": "consul.api.acl.ACL.logout",
    "كونسول_ابي_اكل_ACL_لوجين": "consul.api.acl.ACL.login",
    "كونسول_ابي_اكل_اكل_لوجين_نتيجة": "consul.api.acl.AclLoginResult",
    "كونسول_ابي_اكل_اوث_ميثود_اكل_اوث_ميثود": "consul.api.acl.auth_method.AclAuthMethod",
    "كونسول_ابي_اكل_اوث_ميثود_اوث_ميثود": "consul.api.acl.auth_method.AuthMethod",
    "كونسول_ابي_اكل_اوث_ميثود_اوث_ميثود_إنشاء": "consul.api.acl.auth_method.AuthMethod.create",
    "كونسول_ابي_اكل_اوث_ميثود_اوث_ميثود_احذف": "consul.api.acl.auth_method.AuthMethod.delete",
    "كونسول_ابي_اكل_اوث_ميثود_اوث_ميثود_اقرأ": "consul.api.acl.auth_method.AuthMethod.read",
    "كونسول_ابي_اكل_اوث_ميثود_اوث_ميثود_حدّث": "consul.api.acl.auth_method.AuthMethod.update",
    "كونسول_ابي_اكل_اوث_ميثود_اوث_ميثود_قائمة": "consul.api.acl.auth_method.AuthMethod.list",
    "كونسول_ابي_اكل_بوليسي_بوليسي": "consul.api.acl.policy.Policy",
    "كونسول_ابي_اكل_بوليسي_بوليسي_إنشاء": "consul.api.acl.policy.Policy.create",
    "كونسول_ابي_اكل_بوليسي_بوليسي_احذف": "consul.api.acl.policy.Policy.delete",
    "كونسول_ابي_اكل_بوليسي_بوليسي_اقرأ": "consul.api.acl.policy.Policy.read",
    "كونسول_ابي_اكل_بوليسي_بوليسي_حدّث": "consul.api.acl.policy.Policy.update",
    "كونسول_ابي_اكل_بوليسي_بوليسي_قائمة": "consul.api.acl.policy.Policy.list",
    "كونسول_ابي_اكل_بيندينج_رول_اكل_بيندينج_رول": "consul.api.acl.binding_rule.AclBindingRule",
    "كونسول_ابي_اكل_بيندينج_رول_بيندينج_رول": "consul.api.acl.binding_rule.BindingRule",
    "كونسول_ابي_اكل_بيندينج_رول_بيندينج_رول_إنشاء": "consul.api.acl.binding_rule.BindingRule.create",
    "كونسول_ابي_اكل_بيندينج_رول_بيندينج_رول_احذف": "consul.api.acl.binding_rule.BindingRule.delete",
    "كونسول_ابي_اكل_بيندينج_رول_بيندينج_رول_اقرأ": "consul.api.acl.binding_rule.BindingRule.read",
    "كونسول_ابي_اكل_بيندينج_رول_بيندينج_رول_حدّث": "consul.api.acl.binding_rule.BindingRule.update",
    "كونسول_ابي_اكل_بيندينج_رول_بيندينج_رول_قائمة": "consul.api.acl.binding_rule.BindingRule.list",
    "كونسول_ابي_اكل_توكين_اكل_بوليسي_لينك": "consul.api.acl.token.AclPolicyLink",
    "كونسول_ابي_اكل_توكين_اكل_توكين": "consul.api.acl.token.AclToken",
    "كونسول_ابي_اكل_توكين_بارس_يدينتيتيس": "consul.api.acl.token.parse_identities",
    "كونسول_ابي_اكل_توكين_توكين": "consul.api.acl.token.Token",
    "كونسول_ابي_اكل_توكين_توكين_إنشاء": "consul.api.acl.token.Token.create",
    "كونسول_ابي_اكل_توكين_توكين_احذف": "consul.api.acl.token.Token.delete",
    "كونسول_ابي_اكل_توكين_توكين_اقرأ": "consul.api.acl.token.Token.read",
    "كونسول_ابي_اكل_توكين_توكين_اقرأ_سيلف": "consul.api.acl.token.Token.read_self",
    "كونسول_ابي_اكل_توكين_توكين_حدّث": "consul.api.acl.token.Token.update",
    "كونسول_ابي_اكل_توكين_توكين_قائمة": "consul.api.acl.token.Token.list",
    "كونسول_ابي_اكل_توكين_توكين_كلون": "consul.api.acl.token.Token.clone",
    "كونسول_ابي_اكل_تيمبلاتيد_بوليسي_تيمبلاتيد_بوليسي": "consul.api.acl.templated_policy.TemplatedPolicy",
    "كونسول_ابي_اكل_تيمبلاتيد_بوليسي_تيمبلاتيد_بوليسي_اقرأ": "consul.api.acl.templated_policy.TemplatedPolicy.read",
    "كونسول_ابي_اكل_تيمبلاتيد_بوليسي_تيمبلاتيد_بوليسي_بريفيو": "consul.api.acl.templated_policy.TemplatedPolicy.preview",
    "كونسول_ابي_اكل_تيمبلاتيد_بوليسي_تيمبلاتيد_بوليسي_قائمة": "consul.api.acl.templated_policy.TemplatedPolicy.list",
    "كونسول_ابي_اكل_رول_اكل_بوليسي_لينك": "consul.api.acl.role.AclPolicyLink",
    "كونسول_ابي_اكل_رول_اكل_تيمبلاتيد_بوليسي": "consul.api.acl.role.AclTemplatedPolicy",
    "كونسول_ابي_اكل_رول_اكل_رول": "consul.api.acl.role.AclRole",
    "كونسول_ابي_اكل_رول_اكل_سيرفيك_يدينتيتي": "consul.api.acl.role.AclServiceIdentity",
    "كونسول_ابي_اكل_رول_اكل_نود_يدينتيتي": "consul.api.acl.role.AclNodeIdentity",
    "كونسول_ابي_اكل_رول_رول": "consul.api.acl.role.Role",
    "كونسول_ابي_اكل_رول_رول_إنشاء": "consul.api.acl.role.Role.create",
    "كونسول_ابي_اكل_رول_رول_احذف": "consul.api.acl.role.Role.delete",
    "كونسول_ابي_اكل_رول_رول_اقرأ": "consul.api.acl.role.Role.read",
    "كونسول_ابي_اكل_رول_رول_اقرأ_حسب_اسم": "consul.api.acl.role.Role.read_by_name",
    "كونسول_ابي_اكل_رول_رول_حدّث": "consul.api.acl.role.Role.update",
    "كونسول_ابي_اكل_رول_رول_قائمة": "consul.api.acl.role.Role.list",
    "كونسول_ابي_تكسن_تكسن": "consul.api.txn.Txn",
    "كونسول_ابي_تكسن_تكسن_بوت": "consul.api.txn.Txn.put",
    "كونسول_ابي_ديسكوفيري_سلسلة_ديسكوفيري_سلسلة": "consul.api.discovery_chain.DiscoveryChain",
    "كونسول_ابي_ديسكوفيري_سلسلة_ديسكوفيري_سلسلة_جلب": "consul.api.discovery_chain.DiscoveryChain.get",
    "كونسول_ابي_ديسكوفيري_سلسلة_ديسكوفيري_سلسلة_ريسبونس": "consul.api.discovery_chain.DiscoveryChainResponse",
    "كونسول_ابي_ستاتوس_ستاتوس": "consul.api.status.Status",
    "كونسول_ابي_ستاتوس_ستاتوس_بيرس": "consul.api.status.Status.peers",
    "كونسول_ابي_ستاتوس_ستاتوس_ليدير": "consul.api.status.Status.leader",
    "كونسول_ابي_سنابشوت_سنابشوت": "consul.api.snapshot.Snapshot",
    "كونسول_ابي_سنابشوت_سنابشوت_ريستور": "consul.api.snapshot.Snapshot.restore",
    "كونسول_ابي_سنابشوت_سنابشوت_ساف": "consul.api.snapshot.Snapshot.save",
    "كونسول_ابي_سيسيون_سيسيون": "consul.api.session.Session",
    "كونسول_ابي_سيسيون_سيسيون_إنشاء": "consul.api.session.Session.create",
    "كونسول_ابي_سيسيون_سيسيون_ديستروي": "consul.api.session.Session.destroy",
    "كونسول_ابي_سيسيون_سيسيون_رينيو": "consul.api.session.Session.renew",
    "كونسول_ابي_سيسيون_سيسيون_قائمة": "consul.api.session.Session.list",
    "كونسول_ابي_سيسيون_سيسيون_معلومات": "consul.api.session.Session.info",
    "كونسول_ابي_سيسيون_سيسيون_نود": "consul.api.session.Session.node",
    "كونسول_ابي_كاتالوج_كاتالوج": "consul.api.catalog.Catalog",
    "كونسول_ابي_كاتالوج_كاتالوج_جاتيوي_سيرفيسيس": "consul.api.catalog.Catalog.gateway_services",
    "كونسول_ابي_كاتالوج_كاتالوج_داتاسينتيرس": "consul.api.catalog.Catalog.datacenters",
    "كونسول_ابي_كاتالوج_كاتالوج_ديريجيستير": "consul.api.catalog.Catalog.deregister",
    "كونسول_ابي_كاتالوج_كاتالوج_ريجيستير": "consul.api.catalog.Catalog.register",
    "كونسول_ابي_كاتالوج_كاتالوج_سيرفيسيس": "consul.api.catalog.Catalog.services",
    "كونسول_ابي_كاتالوج_كاتالوج_سيرفيك": "consul.api.catalog.Catalog.service",
    "كونسول_ابي_كاتالوج_كاتالوج_كونيكت": "consul.api.catalog.Catalog.connect",
    "كونسول_ابي_كاتالوج_كاتالوج_نود": "consul.api.catalog.Catalog.node",
    "كونسول_ابي_كاتالوج_كاتالوج_نوديس": "consul.api.catalog.Catalog.nodes",
    "كونسول_ابي_كف_KV": "consul.api.kv.KV",
    "كونسول_ابي_كف_KV_احذف": "consul.api.kv.KV.delete",
    "كونسول_ابي_كف_KV_بوت": "consul.api.kv.KV.put",
    "كونسول_ابي_كف_KV_جلب": "consul.api.kv.KV.get",
    "كونسول_ابي_كورديناتيس_كوردينات": "consul.api.coordinates.Coordinate",
    "كونسول_ابي_كورديناتيس_كوردينات_حدّث": "consul.api.coordinates.Coordinate.update",
    "كونسول_ابي_كورديناتيس_كوردينات_داتاسينتيرس": "consul.api.coordinates.Coordinate.datacenters",
    "كونسول_ابي_كورديناتيس_كوردينات_نود": "consul.api.coordinates.Coordinate.node",
    "كونسول_ابي_كورديناتيس_كوردينات_نوديس": "consul.api.coordinates.Coordinate.nodes",
    "كونسول_ابي_كونيكت_كونيكت": "consul.api.connect.Connect",
    "كونسول_ابي_كونيكت_ينتينتيون": "consul.api.connect.Intention",
    "كونسول_ابي_كويري_كويري": "consul.api.query.Query",
    "كونسول_ابي_كويري_كويري_إنشاء": "consul.api.query.Query.create",
    "كونسول_ابي_كويري_كويري_احذف": "consul.api.query.Query.delete",
    "كونسول_ابي_كويري_كويري_جلب": "consul.api.query.Query.get",
    "كونسول_ابي_كويري_كويري_حدّث": "consul.api.query.Query.update",
    "كونسول_ابي_كويري_كويري_قائمة": "consul.api.query.Query.list",
    "كونسول_ابي_كويري_كويري_يكسبلين": "consul.api.query.Query.explain",
    "كونسول_ابي_كويري_كويري_يكسيكوت": "consul.api.query.Query.execute",
    "كونسول_ابي_هيلث_هيلث": "consul.api.health.Health",
    "كونسول_ابي_هيلث_هيلث_تشيكس": "consul.api.health.Health.checks",
    "كونسول_ابي_هيلث_هيلث_حالة": "consul.api.health.Health.state",
    "كونسول_ابي_هيلث_هيلث_سيرفيك": "consul.api.health.Health.service",
    "كونسول_ابي_هيلث_هيلث_كونيكت": "consul.api.health.Health.connect",
    "كونسول_ابي_هيلث_هيلث_نود": "consul.api.health.Health.node",
    "كونسول_ابي_هيلث_هيلث_ينجريس": "consul.api.health.Health.ingress",
    "كونسول_ابي_وبيراتور_اوتوبيلوت_سيرفير_هيلث": "consul.api.operator.AutopilotServerHealth",
    "كونسول_ابي_وبيراتور_اوتوبيلوت_كونفيجوراتيون": "consul.api.operator.AutopilotConfiguration",
    "كونسول_ابي_وبيراتور_اوتوبيلوت_هيلث": "consul.api.operator.AutopilotHealth",
    "كونسول_ابي_وبيراتور_كيرينج_ريسبونس": "consul.api.operator.KeyringResponse",
    "كونسول_ابي_وبيراتور_وبيراتور": "consul.api.operator.Operator",
    "كونسول_ابي_وبيراتور_وبيراتور_اوتوبيلوت_كونفيجوراتيون": "consul.api.operator.Operator.autopilot_configuration",
    "كونسول_ابي_وبيراتور_وبيراتور_اوتوبيلوت_هيلث": "consul.api.operator.Operator.autopilot_health",
    "كونسول_ابي_وبيراتور_وبيراتور_حدّث_اوتوبيلوت_كونفيجوراتيون": "consul.api.operator.Operator.update_autopilot_configuration",
    "كونسول_ابي_وبيراتور_وبيراتور_رافت_إعداد": "consul.api.operator.Operator.raft_config",
    "كونسول_ابي_وبيراتور_وبيراتور_رافت_احذف_بير": "consul.api.operator.Operator.raft_remove_peer",
    "كونسول_ابي_وبيراتور_وبيراتور_رافت_ترانسفير_ليدير": "consul.api.operator.Operator.raft_transfer_leader",
    "كونسول_ابي_وبيراتور_وبيراتور_كيرينج_احذف": "consul.api.operator.Operator.keyring_remove",
    "كونسول_ابي_وبيراتور_وبيراتور_كيرينج_قائمة": "consul.api.operator.Operator.keyring_list",
    "كونسول_ابي_وبيراتور_وبيراتور_كيرينج_وس": "consul.api.operator.Operator.keyring_use",
    "كونسول_ابي_وبيراتور_وبيراتور_كيرينج_ينستال": "consul.api.operator.Operator.keyring_install",
    "كونسول_ابي_وبيراتور_وبيراتور_وساج": "consul.api.operator.Operator.usage",
    "كونسول_ابي_وبيراتور_وساج_داتاسينتير": "consul.api.operator.UsageDatacenter",
    "كونسول_ابي_وبيراتور_وساج_ريسبونس": "consul.api.operator.UsageResponse",
    "كونسول_ابي_يفينت_يفينت": "consul.api.event.Event",
    "كونسول_ابي_يفينت_يفينت_فير": "consul.api.event.Event.fire",
    "كونسول_ابي_يفينت_يفينت_قائمة": "consul.api.event.Event.list",
    "كونسول_تشيك_تشيك": "consul.check.Check",
    "كونسول_تشيك_تشيك_تكب": "consul.check.Check.tcp",
    "كونسول_تشيك_تشيك_جربك": "consul.check.Check.grpc",
    "كونسول_تشيك_تشيك_دوكير": "consul.check.Check.docker",
    "كونسول_تشيك_تشيك_سكريبت": "consul.check.Check.script",
    "كونسول_تشيك_تشيك_مدة_حياة": "consul.check.Check.ttl",
    "كونسول_تشيك_تشيك_هتب": "consul.check.Check.http",
    "كونسول_تورنادو_HTTP_كلينت": "consul.tornado.HTTPClient",
    "كونسول_تورنادو_HTTP_كلينت_احذف": "consul.tornado.HTTPClient.delete",
    "كونسول_تورنادو_HTTP_كلينت_بوت": "consul.tornado.HTTPClient.put",
    "كونسول_تورنادو_HTTP_كلينت_بوست": "consul.tornado.HTTPClient.post",
    "كونسول_تورنادو_HTTP_كلينت_جلب": "consul.tornado.HTTPClient.get",
    "كونسول_تورنادو_HTTP_كلينت_ريسبونس": "consul.tornado.HTTPClient.response",
    "كونسول_تورنادو_كونسول": "consul.tornado.Consul",
    "كونسول_تورنادو_كونسول_كونيكت": "consul.tornado.Consul.connect",
    "كونسول_رد_نداء_CB": "consul.callback.CB",
    "كونسول_رد_نداء_CB_بولين": "consul.callback.CB.boolean",
    "كونسول_رد_نداء_CB_بيناري": "consul.callback.CB.binary",
    "كونسول_رد_نداء_CB_جسون": "consul.callback.CB.json",
    "كونسول_ستد_HTTP_كلينت": "consul.std.HTTPClient",
    "كونسول_ستد_HTTP_كلينت_أغلق": "consul.std.HTTPClient.close",
    "كونسول_ستد_HTTP_كلينت_احذف": "consul.std.HTTPClient.delete",
    "كونسول_ستد_HTTP_كلينت_بوت": "consul.std.HTTPClient.put",
    "كونسول_ستد_HTTP_كلينت_بوست": "consul.std.HTTPClient.post",
    "كونسول_ستد_HTTP_كلينت_جلب": "consul.std.HTTPClient.get",
    "كونسول_ستد_HTTP_كلينت_ريسبونس": "consul.std.HTTPClient.response",
    "كونسول_ستد_HTTP_كلينت_مهلة": "consul.std.HTTPClient.timeout",
    "كونسول_ستد_بارس_دوراتيون": "consul.std.parse_duration",
    "كونسول_ستد_كونسول": "consul.std.Consul",
    "كونسول_ستد_كونسول_هتب_كونيكت": "consul.std.Consul.http_connect",
    "كونسول_يكسيبتيونس_ACL_بيرميسيون_دينيد": "consul.exceptions.ACLPermissionDenied",
    "كونسول_يكسيبتيونس_ACL_ديسابليد": "consul.exceptions.ACLDisabled",
    "كونسول_يكسيبتيونس_باد_ريكويست": "consul.exceptions.BadRequest",
    "كونسول_يكسيبتيونس_كلينت_خطأ": "consul.exceptions.ClientError",
    "كونسول_يكسيبتيونس_كونسول_استثناء": "consul.exceptions.ConsulException",
    "كونسول_يكسيبتيونس_مهلة": "consul.exceptions.Timeout",
    "كونسول_يكسيبتيونس_نوت_فاوند": "consul.exceptions.NotFound",
    "كونسول_يو_HTTP_كلينت": "consul.aio.HTTPClient",
    "كونسول_يو_HTTP_كلينت_أغلق": "consul.aio.HTTPClient.close",
    "كونسول_يو_HTTP_كلينت_احذف": "consul.aio.HTTPClient.delete",
    "كونسول_يو_HTTP_كلينت_بوت": "consul.aio.HTTPClient.put",
    "كونسول_يو_HTTP_كلينت_بوست": "consul.aio.HTTPClient.post",
    "كونسول_يو_HTTP_كلينت_جلب": "consul.aio.HTTPClient.get",
    "كونسول_يو_كونسول": "consul.aio.Consul",
    "كونسول_يو_كونسول_أغلق": "consul.aio.Consul.close",
    "كونسول_يو_كونسول_هتب_كونيكت": "consul.aio.Consul.http_connect",
}

PY_CONSUL_CONSTS = {
    "كونسول_أساس_TYPE_تشيكينج": "consul.base.TYPE_CHECKING",
    "كونسول_رد_نداء_TYPE_تشيكينج": "consul.callback.TYPE_CHECKING",
    "كونسول_ستد_افتراضي_WAIT": "consul.std.DEFAULT_WAIT",
    "كونسول_ستد_افتراضي_مهلة": "consul.std.DEFAULT_TIMEOUT",
}

IMPORT_MODULES = ['consul', 'consul.aio', 'consul.api.acl', 'consul.api.acl.auth_method', 'consul.api.acl.binding_rule', 'consul.api.acl.policy', 'consul.api.acl.role', 'consul.api.acl.templated_policy', 'consul.api.acl.token', 'consul.api.agent', 'consul.api.catalog', 'consul.api.config', 'consul.api.connect', 'consul.api.coordinates', 'consul.api.discovery_chain', 'consul.api.event', 'consul.api.health', 'consul.api.kv', 'consul.api.operator', 'consul.api.query', 'consul.api.session', 'consul.api.snapshot', 'consul.api.status', 'consul.api.txn', 'consul.base', 'consul.callback', 'consul.check', 'consul.exceptions', 'consul.std', 'consul.tornado']
IMPORT_CHECK = r"(?<![\w.])(?:consul)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PY_CONSUL_HELP = [
    "# py_consul - مكتبة consul للغة APL",
]

_PY_CONSUL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _py_consul_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PY_CONSUL_CONSTS:
        return PY_CONSUL_CONSTS[word]
    if word in PY_CONSUL_FUNCS:
        return PY_CONSUL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PY_CONSUL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PY_CONSUL_TOKEN.sub(_py_consul_replace, text)
